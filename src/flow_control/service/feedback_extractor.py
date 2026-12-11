"""FeedbackExtractor Step.

外部 I/O を持たず、各 Step の結果と、品質指標に使うリクエストの入力をサービス境界の FeedbackValues に写像する。
"""

from __future__ import annotations

from collections import Counter, defaultdict
from statistics import median

from ..detour_routing import DetourResult
from ..domain.enums import FlowDirection, Mode
from ..domain.graph import EdgeID, Graph
from ..domain.history import HistoryDigest
from ..domain.observations import ConfidenceFlag, Observations
from ..forecasting import ForecastResult
from ..optimization import DirectionChangeType, OptimizeResult, RestrictionAction
from ..optimization.results import OptimizationResult
from .config import ResolvedConfig
from .feedback import (
    ComputeMeta,
    DetourMetrics,
    DirectionChangeSummary,
    FeedbackValues,
    ForecastSummary,
    ObjectiveValues,
    PredictionActualDiff,
    QualityMetrics,
    ReachabilityConstraints,
    ReferenceUsageReport,
    RestrictionMetrics,
    RestrictionReason,
    TagObservation,
)


def extract_feedback(
    forecast_result: ForecastResult,
    detour_result: DetourResult,
    optimize_result: OptimizeResult,
    previous_result: OptimizationResult | None,
    graph: Graph,
    observations: Observations,
    history_digest: HistoryDigest,
    config: ResolvedConfig,
    mode: Mode,
) -> FeedbackValues:
    """Extract the v0 feedback contract from completed module results."""
    result = optimize_result.optimization_result
    stats = optimize_result.solver_stats
    report = optimize_result.constraint_report
    fallback = forecast_result.fallback_usage

    changes = Counter(proposal.change_type for proposal in result.direction_proposal)
    previous_objective = previous_result.objective_values if previous_result is not None else None
    prediction_diff = None
    if previous_objective is not None:
        prediction_diff = PredictionActualDiff(
            expected_tau_star=previous_objective.tau_star,
            actual_tau_star=result.objective_values.tau_star,
            delta=result.objective_values.tau_star - previous_objective.tau_star,
        )

    effective_paths = sum(item.k_effective for item in detour_result.detour_sets)
    return FeedbackValues(
        compute_meta=ComputeMeta(
            mode=mode,
            optimization_mode=config.optimization_mode,
            solver_phase1_ms=stats.phase1_ms,
            solver_phase2_ms=stats.phase2_ms,
            solver_phase1_status=stats.phase1_status.value,
            solver_phase2_status=stats.phase2_status.value,
            reachability_constraints=ReachabilityConstraints(
                local=report.local_reachability_satisfied,
                boundary=report.boundary_reachability_satisfied,
            ),
        ),
        objective_values=ObjectiveValues(
            tau_star=result.objective_values.tau_star,
            throughput=result.objective_values.throughput,
        ),
        per_tag_observations=_per_tag_observations(graph, forecast_result),
        prediction_actual_diff=prediction_diff,
        reference_usage=ReferenceUsageReport(
            used_tags=tuple(item.attribute_tag for item in fallback.reference_sample_counts),
            used_default=bool(fallback.used_default_edges),
            used_edges_count=len(fallback.used_reference_edges),
        ),
        quality_metrics=QualityMetrics(
            vector_coverage_ratio=_vector_coverage_ratio(graph, observations),
            low_confidence_arc_ratio=_low_confidence_arc_ratio(graph, observations),
            history_completeness=history_digest.completeness,
        ),
        detour_metrics=DetourMetrics(
            k_requested=config.k_shortest_paths,
            k_effective=effective_paths,
            paths_actually_used_ratio=(
                optimize_result.detour_paths_used / effective_paths if effective_paths else 0.0
            ),
        ),
        restriction_metrics=(
            _restriction_metrics(result) if config.restriction_proposal_enabled else None
        ),
        direction_change_summary=DirectionChangeSummary(
            convert=changes[DirectionChangeType.CONVERT_ONEWAY],
            release=changes[DirectionChangeType.RELEASE_ONEWAY],
            flip=changes[DirectionChangeType.FLIP_ONEWAY],
        ),
        forecast_summary=ForecastSummary(
            node_demand=forecast_result.node_demand,
            reproduction_error=forecast_result.reproduction_error,
            estimation_resolution=forecast_result.estimation_resolution,
        ),
    )


def _per_tag_observations(
    graph: Graph, forecast_result: ForecastResult
) -> tuple[TagObservation, ...]:
    etas: defaultdict[str, list[float]] = defaultdict(list)
    for item in forecast_result.arc_flow_sensitivity:
        edge = graph.edge_of(item.edge_id)
        for tag in dict.fromkeys(edge.attribute_tags if edge is not None else ()):
            etas[tag].append(item.eta)
    return tuple(
        TagObservation(attribute_tag=tag, eta_estimate=median(values), edge_count=len(values))
        for tag, values in sorted(etas.items())
    )


def _restriction_metrics(result: OptimizationResult) -> RestrictionMetrics:
    restricting = [
        proposal
        for proposal in result.restriction_proposal
        if proposal.action is not RestrictionAction.RESUME
    ]
    reasons = Counter(RestrictionReason(proposal.reason.value) for proposal in restricting)
    return RestrictionMetrics(
        proposed_count=len(restricting),
        by_reason=tuple(sorted(reasons.items(), key=lambda item: item[0].value)),
    )


def _vector_coverage_ratio(graph: Graph, observations: Observations) -> float:
    edges = {edge.edge_id for edge in graph.enabled_edges()}
    if not edges:
        return 0.0
    observed = {
        (item.edge_id, item.direction) for item in observations.arc_flows if item.edge_id in edges
    }
    covered = observed - _low_confidence_arcs(edges, observations)
    return len(covered) / (2 * len(edges))


def _low_confidence_arc_ratio(graph: Graph, observations: Observations) -> float:
    edges = {edge.edge_id for edge in graph.enabled_edges()}
    if not edges:
        return 0.0
    return len(_low_confidence_arcs(edges, observations)) / (2 * len(edges))


def _low_confidence_arcs(
    edges: set[EdgeID], observations: Observations
) -> set[tuple[EdgeID, FlowDirection]]:
    low = {ConfidenceFlag.HOLD, ConfidenceFlag.INVALID}
    arcs = {
        (item.edge_id, item.direction)
        for item in observations.arc_flows
        if item.edge_id in edges and item.confidence_flag in low
    }
    arcs |= {
        (item.edge_id, direction)
        for item in observations.arc_scalar_flows
        if item.edge_id in edges and item.confidence_flag in low
        for direction in FlowDirection
    }
    return arcs
