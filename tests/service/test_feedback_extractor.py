from datetime import UTC, datetime

import pytest

from flow_control.detour_routing import DetourPath, DetourResult, DetourSet
from flow_control.domain.enums import (
    CurrentDirection,
    DirectionConstraint,
    Mode,
    ObservationType,
)
from flow_control.domain.graph import Edge, EdgeID, Graph, NodeID
from flow_control.domain.history import HistoryDigest
from flow_control.domain.observations import Observations
from flow_control.forecasting import ForecastResult
from flow_control.forecasting.sensitivity import ArcFlowSensitivity
from flow_control.optimization import (
    ConstraintReport,
    OptimizationResult,
    OptimizeResult,
    Phase2Status,
    RestrictionAction,
    RestrictionProposal,
    SolverStats,
    SolverStatus,
)
from flow_control.optimization import RestrictionReason as Reason
from flow_control.service import ResolvedConfig, RestrictionReason, TagObservation
from flow_control.service.feedback_extractor import extract_feedback


def _edge(edge_id: str, *tags: str) -> Edge:
    return Edge(
        EdgeID(edge_id),
        NodeID("a"),
        NodeID("b"),
        DirectionConstraint.BIDIRECTIONAL_PRIOR,
        CurrentDirection.BIDIRECTIONAL,
        True,
        ObservationType.VECTOR,
        attribute_tags=tags,
    )


def _restriction(edge_id: str, action: RestrictionAction, reason: Reason) -> RestrictionProposal:
    return RestrictionProposal(EdgeID(edge_id), action, None, reason)


def _extract(
    *,
    graph: Graph | None = None,
    etas: tuple[tuple[str, float], ...] = (),
    k_effective: tuple[int, ...] = (),
    detour_paths_used: int = 0,
    restrictions: tuple[RestrictionProposal, ...] = (),
    restriction_enabled: bool = False,
):
    detour_sets = tuple(
        DetourSet(
            EdgeID(f"o{i}"),
            (NodeID("a"), NodeID("b")),
            tuple(DetourPath((EdgeID(f"p{i}{j}"),), 1.0, False) for j in range(k)),
            k,
        )
        for i, k in enumerate(k_effective)
    )
    optimize_result = OptimizeResult(
        OptimizationResult(restriction_proposal=restrictions),
        SolverStats("test", SolverStatus.OPTIMAL, Phase2Status.SKIPPED, 0, 0, 0.0, None),
        ConstraintReport(True, True, (), False),
        detour_paths_used,
    )
    return extract_feedback(
        ForecastResult(
            arc_flow_sensitivity=tuple(
                ArcFlowSensitivity(EdgeID(edge_id), eta) for edge_id, eta in etas
            )
        ),
        DetourResult(detour_sets),
        optimize_result,
        None,
        graph or Graph(),
        Observations(observed_at=datetime(2026, 7, 20, tzinfo=UTC)),
        HistoryDigest(),
        ResolvedConfig(restriction_proposal_enabled=restriction_enabled),
        Mode.OPEN,
    )


def test_per_tag_observations_take_the_median_eta_of_the_tagged_vector_edges() -> None:
    graph = Graph(
        edges=(
            _edge("e1", "wide", "indoor"),
            _edge("e2", "wide"),
            _edge("e3", "wide", "wide"),
            _edge("e4"),
        )
    )

    feedback = _extract(graph=graph, etas=(("e1", 0.2), ("e2", 0.6), ("e3", 0.3), ("e4", 0.9)))

    assert feedback.per_tag_observations == (
        TagObservation("indoor", 0.2, edge_count=1),
        TagObservation("wide", 0.3, edge_count=3),
    )


@pytest.mark.parametrize(
    ("k_effective", "used", "ratio"),
    [((), 0, 0.0), ((0,), 0, 0.0), ((2, 2), 1, 0.25), ((3,), 3, 1.0)],
)
def test_paths_actually_used_ratio_divides_flow_carrying_paths_by_enumerated_paths(
    k_effective, used, ratio
) -> None:
    feedback = _extract(k_effective=k_effective, detour_paths_used=used)

    assert feedback.detour_metrics is not None
    assert feedback.detour_metrics.k_effective == sum(k_effective)
    assert feedback.detour_metrics.paths_actually_used_ratio == ratio


def test_restriction_metrics_count_restricting_proposals_by_reason() -> None:
    restrictions = (
        _restriction("e1", RestrictionAction.CLOSE, Reason.RESIDUAL_TAU),
        _restriction("e2", RestrictionAction.LIMIT, Reason.OVERLOAD),
        _restriction("e3", RestrictionAction.LIMIT, Reason.RESIDUAL_TAU),
        _restriction("e4", RestrictionAction.RESUME, Reason.PUNCTURE),
    )

    feedback = _extract(restrictions=restrictions, restriction_enabled=True)

    assert feedback.restriction_metrics is not None
    assert feedback.restriction_metrics.proposed_count == 3
    assert feedback.restriction_metrics.by_reason == (
        (RestrictionReason.OVERLOAD, 1),
        (RestrictionReason.RESIDUAL_TAU, 2),
    )


def test_restriction_metrics_are_unset_while_restriction_proposals_are_disabled() -> None:
    assert _extract().restriction_metrics is None
