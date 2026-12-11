import time
from dataclasses import replace
from datetime import UTC, datetime
from types import SimpleNamespace

import pytest

import flow_control.service.handler as handler_module
from flow_control.detection.state import DetectionState, QueuedTrigger, QueuedTriggerKind
from flow_control.detection.triggers import Event, EventKind
from flow_control.domain.enums import (
    BoundaryDirection,
    CurrentDirection,
    DirectionConstraint,
    FlowDirection,
    NodeKind,
    ObservationType,
)
from flow_control.domain.graph import Boundary, Edge, EdgeID, Graph, Node, NodeID
from flow_control.domain.history import HistoryDigest
from flow_control.domain.observations import ArcFlow, ArcScalarFlow, ConfidenceFlag, Observations
from flow_control.domain.references import Reference
from flow_control.forecasting import forecast as forecasting_forecast
from flow_control.optimization import SolverStatus
from flow_control.optimization import optimize as optimization_optimize
from flow_control.service import (
    EventContext,
    EventTerm,
    FallbackKind,
    GraphSizeLimit,
    OptimizationMode,
    Request,
    ResolvedConfig,
    StepKind,
    StepStatus,
    TenantContext,
    Verdict,
    WarningCode,
    handle_request,
)

NOW = datetime(2026, 7, 20, tzinfo=UTC)


def _request(graph: Graph | None = None) -> Request:
    return Request(
        request_id="request-1",
        tenant_context=TenantContext("tenant-1"),
        event_context=EventContext(EventTerm.LONG),
        graph=graph or Graph(),
        observations=Observations(observed_at=NOW),
        history_digest=HistoryDigest(),
        detection_state=DetectionState(),
        references=Reference(),
        config=ResolvedConfig(),
        server_time=NOW,
    )


def _danger_request() -> Request:
    a, b, edge_id = NodeID("a"), NodeID("b"), EdgeID("e")
    graph = Graph(
        nodes=(
            Node(
                a,
                NodeKind.GOAL,
                True,
                boundary=Boundary(BoundaryDirection.ENTRY_AND_EXIT, active=True),
            ),
            Node(
                b,
                NodeKind.GOAL,
                True,
                boundary=Boundary(BoundaryDirection.ENTRY_AND_EXIT, active=True),
            ),
        ),
        edges=(
            Edge(
                edge_id,
                a,
                b,
                DirectionConstraint.BIDIRECTIONAL_PRIOR,
                CurrentDirection.BIDIRECTIONAL,
                True,
                ObservationType.VECTOR,
            ),
        ),
    )
    return replace(_request(graph), events=(Event(EventKind.DANGER_FLAG_UP, "edge:e", NOW),))


def test_handle_request_returns_no_trigger_without_running_downstream() -> None:
    response = handle_request(_request())

    assert response.verdict is Verdict.SKIPPED_NO_TRIGGER
    assert response.optimization_result is None
    assert response.feedback_values is None
    assert [item.step.value for item in response.diagnostics.steps_executed] == [
        "VALIDATION",
        "MODE_DECISION",
        "DETECTION",
    ]


def test_handle_request_rejects_unknown_schema() -> None:
    request = _request()
    request = replace(request, schema_version="request/unknown")

    response = handle_request(request)

    assert response.verdict is Verdict.ERROR_INVALID_INPUT
    assert response.updated_detection_state is request.detection_state
    assert [(item.step, item.status) for item in response.diagnostics.steps_executed] == [
        (StepKind.VALIDATION, StepStatus.FAILED)
    ]


def _sized_graph(node_count: int, edge_count: int) -> Graph:
    nodes = tuple(Node(NodeID(f"n{i}"), NodeKind.GOAL, True) for i in range(node_count))
    edges = tuple(
        Edge(
            EdgeID(f"e{i}"),
            nodes[i % node_count].node_id,
            nodes[(i + 1) % node_count].node_id,
            DirectionConstraint.BIDIRECTIONAL_PRIOR,
            CurrentDirection.BIDIRECTIONAL,
            True,
            ObservationType.VECTOR,
        )
        for i in range(edge_count)
    )
    return Graph(nodes=nodes, edges=edges)


def test_handle_request_accepts_graph_at_size_limit() -> None:
    response = handle_request(_request(_sized_graph(20, 100)))

    assert response.verdict is Verdict.SKIPPED_NO_TRIGGER


def test_handle_request_rejects_graph_over_node_limit() -> None:
    response = handle_request(_request(_sized_graph(21, 0)))

    assert response.verdict is Verdict.ERROR_SIZE_EXCEEDED
    assert [(item.step, item.status) for item in response.diagnostics.steps_executed] == [
        (StepKind.VALIDATION, StepStatus.FAILED)
    ]


def test_handle_request_rejects_graph_over_edge_limit() -> None:
    response = handle_request(_request(_sized_graph(20, 101)))

    assert response.verdict is Verdict.ERROR_SIZE_EXCEEDED


def test_handle_request_accepts_graph_over_default_limit_when_limit_is_raised() -> None:
    response = handle_request(
        _request(_sized_graph(50, 150)), graph_size_limit=GraphSizeLimit(nodes=50, edges=150)
    )

    assert response.verdict is Verdict.SKIPPED_NO_TRIGGER


def test_handle_request_rejects_graph_over_raised_node_limit() -> None:
    response = handle_request(
        _request(_sized_graph(51, 0)), graph_size_limit=GraphSizeLimit(nodes=50, edges=150)
    )

    assert response.verdict is Verdict.ERROR_SIZE_EXCEEDED


def test_handle_request_rejects_graph_over_raised_edge_limit() -> None:
    response = handle_request(
        _request(_sized_graph(50, 151)), graph_size_limit=GraphSizeLimit(nodes=50, edges=150)
    )

    assert response.verdict is Verdict.ERROR_SIZE_EXCEEDED


def test_handle_request_runs_all_steps_for_manual_danger_trigger() -> None:
    request = _danger_request()

    response = handle_request(request)

    assert response.verdict is Verdict.OPTIMIZED
    assert response.optimization_result is not None
    assert response.feedback_values is not None
    assert response.updated_detection_state.consecutive_skip_count == 0
    assert [item.step.value for item in response.diagnostics.steps_executed] == [
        "VALIDATION",
        "MODE_DECISION",
        "DETECTION",
        "FORECASTING",
        "DETOUR",
        "OPTIMIZATION",
        "FEEDBACK",
    ]


_OK, _HOLD, _INVALID = ConfidenceFlag.OK, ConfidenceFlag.HOLD, ConfidenceFlag.INVALID


@pytest.mark.parametrize(
    ("flags", "scalar", "ratio"),
    [
        ((), None, 0.0),
        ((_OK, _OK), None, 0.0),
        ((_OK, _INVALID), None, 0.5),
        ((_HOLD, _OK), None, 0.5),
        ((_HOLD, _INVALID), None, 1.0),
        ((_INVALID, _INVALID, _INVALID), None, 1.0),
        ((), _INVALID, 1.0),
    ],
)
def test_handle_request_reports_the_share_of_held_or_invalid_arcs(flags, scalar, ratio) -> None:
    request = _danger_request()
    directions = (FlowDirection.A_TO_B, FlowDirection.B_TO_A, FlowDirection.A_TO_B)
    observations = replace(
        request.observations,
        arc_flows=tuple(
            ArcFlow(EdgeID("e"), direction, 1.0, flag)
            for direction, flag in zip(directions, flags, strict=False)
        ),
        arc_scalar_flows=() if scalar is None else (ArcScalarFlow(EdgeID("e"), 1.0, scalar),),
    )

    response = handle_request(replace(request, observations=observations))

    assert response.verdict is Verdict.OPTIMIZED
    assert response.feedback_values is not None
    assert response.feedback_values.quality_metrics.low_confidence_arc_ratio == ratio
    assert WarningCode.LOW_COVERAGE not in {item.code for item in response.diagnostics.warnings}


@pytest.mark.parametrize(
    ("flags", "scalar", "ratio"),
    [
        ((), None, 0.0),
        ((_OK, _OK), None, 1.0),
        ((_OK, _HOLD), None, 0.5),
        ((_OK, _OK, _INVALID), None, 0.5),
        ((_INVALID, _INVALID), None, 0.0),
        ((), _OK, 0.0),
        ((_OK, _OK), _HOLD, 0.0),
    ],
)
def test_handle_request_reports_the_share_of_ok_vector_arcs(flags, scalar, ratio) -> None:
    request = _danger_request()
    directions = (FlowDirection.A_TO_B, FlowDirection.B_TO_A, FlowDirection.A_TO_B)
    observations = replace(
        request.observations,
        arc_flows=tuple(
            ArcFlow(EdgeID("e"), direction, 1.0, flag)
            for direction, flag in zip(directions, flags, strict=False)
        ),
        arc_scalar_flows=() if scalar is None else (ArcScalarFlow(EdgeID("e"), 1.0, scalar),),
    )

    response = handle_request(replace(request, observations=observations))

    assert response.verdict is Verdict.OPTIMIZED
    assert response.feedback_values is not None
    assert response.feedback_values.quality_metrics.vector_coverage_ratio == ratio


def test_handle_request_leaves_disabled_routes_out_of_the_low_confidence_ratio() -> None:
    request = _danger_request()
    disabled = Edge(
        EdgeID("off"),
        NodeID("a"),
        NodeID("b"),
        DirectionConstraint.BIDIRECTIONAL_PRIOR,
        CurrentDirection.BIDIRECTIONAL,
        False,
        ObservationType.VECTOR,
    )
    graph = replace(request.graph, edges=(*request.graph.edges, disabled))
    observations = replace(
        request.observations,
        arc_flows=(
            ArcFlow(EdgeID("e"), FlowDirection.A_TO_B, 1.0, _INVALID),
            ArcFlow(EdgeID("off"), FlowDirection.A_TO_B, 1.0, _INVALID),
            ArcFlow(EdgeID("off"), FlowDirection.B_TO_A, 1.0, _INVALID),
        ),
    )

    response = handle_request(replace(request, graph=graph, observations=observations))

    assert response.verdict is Verdict.OPTIMIZED
    assert response.feedback_values is not None
    assert response.feedback_values.quality_metrics.low_confidence_arc_ratio == 0.5


def _oneway_danger_request(mode: OptimizationMode) -> Request:
    request = _danger_request()
    edge = replace(
        request.graph.edges[0],
        direction_constraint=DirectionConstraint.LEGAL_FIXED_A_TO_B,
        current_direction=CurrentDirection.A_TO_B,
    )
    return replace(
        request,
        graph=replace(request.graph, edges=(edge,)),
        observations=Observations(
            observed_at=NOW, arc_flows=(ArcFlow(edge.edge_id, FlowDirection.A_TO_B, 5.0),)
        ),
        config=replace(request.config, optimization_mode=mode),
    )


@pytest.mark.parametrize(
    ("mode", "kinds"),
    [
        (
            OptimizationMode.LIGHTWEIGHT,
            (
                FallbackKind.DEFAULT_ETA_USED,
                FallbackKind.LP_INFEASIBLE_HELD,
                FallbackKind.DIRECTION_PROPOSAL_HELD,
            ),
        ),
        (
            OptimizationMode.STRICT,
            (
                FallbackKind.DEFAULT_ETA_USED,
                FallbackKind.INFEASIBLE_LP_RELAXED,
                FallbackKind.DIRECTION_PROPOSAL_HELD,
            ),
        ),
    ],
)
def test_handle_request_records_the_allocation_lp_fallback(mode, kinds) -> None:
    response = handle_request(_oneway_danger_request(mode))

    assert response.verdict is Verdict.OPTIMIZED
    assert tuple(item.kind for item in response.diagnostics.fallbacks_applied) == kinds


def test_handle_request_records_the_relaxed_capacity_hint() -> None:
    request = _danger_request()
    edge = replace(request.graph.edges[0], capacity_hint=1.0)
    request = replace(
        request,
        graph=replace(request.graph, edges=(edge,)),
        observations=Observations(
            observed_at=NOW, arc_flows=(ArcFlow(edge.edge_id, FlowDirection.A_TO_B, 5.0),)
        ),
    )

    response = handle_request(request)

    assert response.verdict is Verdict.OPTIMIZED
    assert response.optimization_result is not None
    assert response.optimization_result.solver_status is SolverStatus.LIGHTWEIGHT
    relaxed = [
        item
        for item in response.diagnostics.fallbacks_applied
        if item.kind is FallbackKind.INFEASIBLE_LP_RELAXED
    ]
    assert [item.reason for item in relaxed] == [
        "capacity_hint raised to the unavoidable flow on e"
    ]


def test_handle_request_records_no_fallback_when_the_allocation_lp_solves() -> None:
    response = handle_request(_danger_request())

    assert response.verdict is Verdict.OPTIMIZED
    assert tuple(item.kind for item in response.diagnostics.fallbacks_applied) == (
        FallbackKind.DEFAULT_ETA_USED,
    )


def test_handle_request_does_not_extend_short_deadline_to_minimum(monkeypatch) -> None:
    budgets = []

    def fake_optimize(*args, **_kwargs):
        budgets.append(args[8])
        return SimpleNamespace(
            optimization_result=SimpleNamespace(solver_status=SolverStatus.TIMEOUT)
        )

    monkeypatch.setattr(handler_module, "optimize", fake_optimize)
    response = handle_request(_danger_request(), deadline=time.monotonic() + 20.0)

    assert response.verdict is Verdict.SKIPPED_TIME
    last = response.diagnostics.steps_executed[-1]
    assert (last.step, last.status) == (StepKind.OPTIMIZATION, StepStatus.FAILED)
    assert budgets
    assert budgets[0] > 0.0
    assert budgets[0] < 30.0


def test_handle_request_reserves_buffer_so_a_solution_under_rpc_deadline_survives(
    monkeypatch,
) -> None:
    budgets = []
    clock = [100.0]

    def budget_consuming_optimize(*args, **kwargs):
        budgets.append(args[8])
        result = optimization_optimize(*args, **kwargs)
        clock[0] += args[8]
        return result

    monkeypatch.setattr(time, "monotonic", lambda: clock[0])
    monkeypatch.setattr(handler_module, "optimize", budget_consuming_optimize)
    response = handle_request(_danger_request(), deadline=170.0)

    assert budgets == [65.0]
    assert response.verdict is Verdict.OPTIMIZED


def test_handle_request_runs_optimization_under_a_short_rpc_deadline(monkeypatch) -> None:
    budgets = []
    clock = [100.0]

    def recording_optimize(*args, **kwargs):
        budgets.append(args[8])
        return optimization_optimize(*args, **kwargs)

    monkeypatch.setattr(time, "monotonic", lambda: clock[0])
    monkeypatch.setattr(handler_module, "optimize", recording_optimize)
    response = handle_request(_danger_request(), deadline=130.0)

    assert response.verdict is Verdict.OPTIMIZED
    assert response.optimization_result is not None
    assert budgets
    assert 0.0 < budgets[0] < 30.0


def test_handle_request_keeps_final_retry_budget_extension(monkeypatch) -> None:
    budgets = []
    request = replace(_danger_request(), detection_state=DetectionState(consecutive_skip_count=3))

    def fake_optimize(*args, **_kwargs):
        budgets.append(args[8])
        return SimpleNamespace(
            optimization_result=SimpleNamespace(solver_status=SolverStatus.TIMEOUT)
        )

    monkeypatch.setattr(handler_module, "optimize", fake_optimize)
    response = handle_request(request)

    assert response.verdict is Verdict.SKIPPED_TIME
    assert budgets
    assert budgets[0] > request.config.lightweight_opt_budget_sec


def _time_out(monkeypatch) -> None:
    def fake_optimize(*_args, **_kwargs):
        return SimpleNamespace(
            optimization_result=SimpleNamespace(solver_status=SolverStatus.TIMEOUT)
        )

    monkeypatch.setattr(handler_module, "optimize", fake_optimize)


def test_handle_request_requeues_a_danger_flag_as_danger_on_time_out(monkeypatch) -> None:
    _time_out(monkeypatch)

    response = handle_request(_danger_request())

    assert response.verdict is Verdict.SKIPPED_TIME
    assert [
        (entry.kind, entry.origin_edge_id)
        for entry in response.updated_detection_state.trigger_queue
    ] == [(QueuedTriggerKind.DANGER, EdgeID("e"))]


def test_handle_request_does_not_requeue_a_route_already_in_the_queue(monkeypatch) -> None:
    _time_out(monkeypatch)
    queued = QueuedTrigger(
        QueuedTriggerKind.HIGH_STAGNATION,
        datetime(2026, 7, 19, 23, 50, tzinfo=UTC),
        datetime(2026, 7, 19, 23, 55, tzinfo=UTC),
        origin_edge_id=EdgeID("e"),
    )
    request = replace(_danger_request(), detection_state=DetectionState(trigger_queue=(queued,)))

    response = handle_request(request)

    assert response.verdict is Verdict.SKIPPED_TIME
    assert [
        (entry.kind, entry.first_fired_at, entry.last_fired_at)
        for entry in response.updated_detection_state.trigger_queue
    ] == [(QueuedTriggerKind.HIGH_STAGNATION, queued.first_fired_at, NOW)]


def test_handle_request_checks_deadline_after_forecasting(monkeypatch) -> None:
    original_forecast = forecasting_forecast
    optimize_called = False
    clock = [100.0]

    def monotonic() -> float:
        return clock[0]

    def slow_forecast(*args, **kwargs):
        result = original_forecast(*args, **kwargs)
        clock[0] = 100.01
        return result

    def fake_optimize(*_args, **_kwargs):
        nonlocal optimize_called
        optimize_called = True
        return SimpleNamespace(
            optimization_result=SimpleNamespace(solver_status=SolverStatus.OPTIMAL)
        )

    monkeypatch.setattr(time, "monotonic", monotonic)
    monkeypatch.setattr(handler_module, "forecast", slow_forecast)
    monkeypatch.setattr(handler_module, "optimize", fake_optimize)
    response = handle_request(_danger_request(), deadline=100.005)

    assert response.verdict is Verdict.SKIPPED_TIME
    assert not optimize_called
    assert [item.step.value for item in response.diagnostics.steps_executed] == [
        "VALIDATION",
        "MODE_DECISION",
        "DETECTION",
        "FORECASTING",
    ]
