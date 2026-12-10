from dataclasses import replace
from datetime import UTC, datetime, timedelta

import pytest

import flow_control.service.handler as handler_module
from flow_control.detection.state import (
    ArcWatchState,
    DetectionState,
    QueuedTrigger,
    QueuedTriggerKind,
    RetriggerEntry,
)
from flow_control.detection.triggers import Event, EventKind
from flow_control.domain import (
    ArcFlow,
    ArcHistoryStat,
    ArcStagnation,
    ArcWindowSeries,
    Boundary,
    BoundaryDirection,
    CurrentDirection,
    DirectionConstraint,
    Edge,
    EdgeID,
    FlowDirection,
    Graph,
    HistoryDigest,
    Node,
    NodeID,
    NodeKind,
    Observations,
    ObservationType,
    Reference,
    TagReference,
)
from flow_control.optimization import optimize as optimization_optimize
from flow_control.rpc.codec import decode_response, encode_response
from flow_control.service import (
    Diagnostics,
    EventContext,
    EventTerm,
    FallbackKind,
    FallbackRecord,
    Request,
    ResolvedConfig,
    Response,
    TenantContext,
    TriggerEvidence,
    TriggerEvidenceSource,
    Verdict,
    Warning,
    WarningCode,
    handle_request,
)

NOW = datetime(2026, 11, 3, 10, 0, tzinfo=UTC)
E = EdgeID("e")
SURGING_LINE = tuple((NOW - timedelta(minutes=10 - i), 10.0 * i) for i in range(10))
STAGNATION_WINDOW = ((NOW - timedelta(minutes=2), 5.0), (NOW - timedelta(minutes=1), 5.0))
SURGE_THRESHOLD = 10.0
STAGNATION_WATCH = ArcWatchState(
    E,
    percentile_breached=True,
    delta_breached=True,
    stagnation_watch_since=NOW - timedelta(minutes=6),
    stagnation_last_held_at=NOW - timedelta(minutes=1),
)


def _graph() -> Graph:
    a, b = NodeID("a"), NodeID("b")
    boundary = Boundary(BoundaryDirection.ENTRY_AND_EXIT, active=True)
    return Graph(
        nodes=(
            Node(a, NodeKind.GOAL, True, boundary=boundary),
            Node(b, NodeKind.GOAL, True, boundary=boundary),
        ),
        edges=(
            Edge(
                E,
                a,
                b,
                DirectionConstraint.BIDIRECTIONAL_PRIOR,
                CurrentDirection.BIDIRECTIONAL,
                True,
                ObservationType.VECTOR,
            ),
        ),
    )


def _combined_trigger_request(state: DetectionState | None = None) -> Request:
    return Request(
        request_id="reasons-1",
        tenant_context=TenantContext("tenant-1"),
        event_context=EventContext(EventTerm.LONG),
        graph=_graph(),
        observations=Observations(
            observed_at=NOW,
            arc_flows=(ArcFlow(E, FlowDirection.A_TO_B, 100.0),),
            arc_stagnations=(ArcStagnation(E, 15.0),),
        ),
        history_digest=HistoryDigest(
            arc_stats=(ArcHistoryStat(E, p90_stagnation=5.0, baseline_stagnation=5.0),),
            window_series=(
                ArcWindowSeries(E, flow_samples=SURGING_LINE, stagnation_samples=STAGNATION_WINDOW),
            ),
        ),
        detection_state=state or DetectionState(arc_watch_states=(STAGNATION_WATCH,)),
        references=Reference(),
        config=ResolvedConfig(surge_rate_threshold_percent_per_min=SURGE_THRESHOLD),
        server_time=NOW,
    )


def _queued(fired_ago: timedelta, origin: EdgeID = E) -> QueuedTrigger:
    return QueuedTrigger(
        QueuedTriggerKind.HIGH_STAGNATION,
        NOW - fired_ago,
        NOW - fired_ago,
        origin_edge_id=origin,
    )


def _in_cooldown(*queue: QueuedTrigger) -> DetectionState:
    return DetectionState(
        cooldown_until=NOW + timedelta(minutes=30),
        trigger_queue=queue,
        arc_watch_states=(STAGNATION_WATCH,),
    )


def _on_the_wire(response: Response) -> Diagnostics:
    diagnostics = decode_response(encode_response(response)).diagnostics
    assert diagnostics == response.diagnostics
    return diagnostics


def _sources(diagnostics: Diagnostics) -> list[TriggerEvidenceSource]:
    return [item.source for item in diagnostics.trigger_evidences]


def test_combined_trigger_fire_carries_both_evidences():
    response = handle_request(_combined_trigger_request())

    assert response.verdict is Verdict.OPTIMIZED
    stagnation, surge = _on_the_wire(response).trigger_evidences
    assert stagnation == TriggerEvidence(
        TriggerEvidenceSource.HIGH_STAGNATION,
        NOW,
        edge_id="e",
        metric_value=15.0,
        threshold_value=5.0,
        duration_min=5.0,
    )
    assert surge.source is TriggerEvidenceSource.SURGE
    assert surge.edge_id == "e"
    assert surge.threshold_value == SURGE_THRESHOLD
    assert surge.metric_value is not None
    assert surge.metric_value > SURGE_THRESHOLD


def test_queued_trigger_carries_the_evidences_of_what_was_queued():
    response = handle_request(_combined_trigger_request(_in_cooldown()))

    assert response.verdict is Verdict.QUEUED
    diagnostics = _on_the_wire(response)
    assert _sources(diagnostics) == [
        TriggerEvidenceSource.HIGH_STAGNATION,
        TriggerEvidenceSource.SURGE,
    ]
    assert [item.queued for item in diagnostics.trigger_evidences] == [False, False]


def test_queue_diversity_fire_carries_the_queue_evidence():
    queue = tuple(_queued(timedelta(minutes=10), EdgeID(f"other-{i}")) for i in range(3))
    request = _combined_trigger_request(_in_cooldown(*queue))

    response = handle_request(request)

    assert response.verdict is Verdict.OPTIMIZED
    diagnostics = _on_the_wire(response)
    assert _sources(diagnostics) == [
        TriggerEvidenceSource.HIGH_STAGNATION,
        TriggerEvidenceSource.SURGE,
        TriggerEvidenceSource.QUEUE_DIVERSITY,
        *[TriggerEvidenceSource.HIGH_STAGNATION] * 3,
    ]
    assert [item.queued for item in diagnostics.trigger_evidences] == [False] * 3 + [True] * 3
    diversity = diagnostics.trigger_evidences[2]
    assert diversity.metric_value == 4.0
    assert diversity.threshold_value == request.config.queue_diversity_threshold


def test_stale_queue_discard_is_reported_with_the_dropped_count():
    request = replace(
        _combined_trigger_request(DetectionState(trigger_queue=(_queued(timedelta(hours=2)),) * 2)),
        observations=Observations(observed_at=NOW),
    )

    response = handle_request(request)

    assert response.verdict is Verdict.SKIPPED_NO_TRIGGER
    assert response.updated_detection_state.trigger_queue == ()
    diagnostics = _on_the_wire(response)
    assert Warning(WarningCode.QUEUE_EXPIRED, (("dropped_count", 2),)) in diagnostics.warnings
    assert diagnostics.trigger_evidences == (
        TriggerEvidence(TriggerEvidenceSource.QUEUE_EXPIRED, NOW, metric_value=2.0),
    )


def _quiet(state: DetectionState) -> Request:
    return replace(_combined_trigger_request(state), observations=Observations(observed_at=NOW))


def test_queue_flush_after_the_cooldown_names_each_queued_route():
    other = EdgeID("other")
    queue = (_queued(timedelta(minutes=3)), _queued(timedelta(minutes=2), other))
    state = DetectionState(trigger_queue=queue, arc_watch_states=(STAGNATION_WATCH,))

    response = handle_request(_quiet(state))

    assert response.verdict is Verdict.OPTIMIZED
    assert _on_the_wire(response).trigger_evidences == (
        TriggerEvidence(
            TriggerEvidenceSource.HIGH_STAGNATION,
            NOW - timedelta(minutes=3),
            edge_id="e",
            queued=True,
        ),
        TriggerEvidence(
            TriggerEvidenceSource.HIGH_STAGNATION,
            NOW - timedelta(minutes=2),
            edge_id="other",
            queued=True,
        ),
    )


def test_cooldown_skip_names_the_routes_waiting_in_the_queue():
    response = handle_request(_quiet(_in_cooldown(_queued(timedelta(minutes=4)))))

    assert response.verdict is Verdict.SKIPPED_COOLDOWN
    assert _on_the_wire(response).trigger_evidences == (
        TriggerEvidence(
            TriggerEvidenceSource.HIGH_STAGNATION,
            NOW - timedelta(minutes=4),
            edge_id="e",
            queued=True,
        ),
    )


def test_danger_flag_during_the_cooldown_fires_now_and_flushes_the_queued_routes():
    other = EdgeID("other")
    state = _in_cooldown(_queued(timedelta(minutes=4), other))
    request = replace(_quiet(state), events=(Event(EventKind.DANGER_FLAG_UP, "edge:e", NOW),))

    response = handle_request(request)

    assert response.verdict is Verdict.OPTIMIZED
    assert _on_the_wire(response).trigger_evidences == (
        TriggerEvidence(TriggerEvidenceSource.DANGER, NOW, edge_id="e"),
        TriggerEvidence(
            TriggerEvidenceSource.HIGH_STAGNATION,
            NOW - timedelta(minutes=4),
            edge_id="other",
            queued=True,
        ),
    )


def test_danger_flag_left_in_the_queue_after_a_timeout_is_marked_as_queued():
    point = NodeID("a")
    requeued = QueuedTrigger(
        QueuedTriggerKind.DANGER,
        NOW - timedelta(minutes=1),
        NOW - timedelta(minutes=1),
        origin_node_id=point,
    )

    response = handle_request(_quiet(_in_cooldown(requeued)))

    assert response.verdict is Verdict.SKIPPED_COOLDOWN
    assert _on_the_wire(response).trigger_evidences == (
        TriggerEvidence(
            TriggerEvidenceSource.DANGER,
            NOW - timedelta(minutes=1),
            node_id="a",
            queued=True,
        ),
    )


def test_cooldown_skip_with_an_empty_queue_has_no_evidence():
    response = handle_request(_quiet(_in_cooldown()))

    assert response.verdict is Verdict.SKIPPED_COOLDOWN
    assert _on_the_wire(response).trigger_evidences == ()


def test_combined_fire_without_p90_carries_the_stagnation_without_a_threshold():
    request = _combined_trigger_request()
    request = replace(
        request,
        history_digest=replace(
            request.history_digest,
            arc_stats=(ArcHistoryStat(E, p90_stagnation=None, baseline_stagnation=5.0),),
        ),
    )

    response = handle_request(request)

    assert response.verdict is Verdict.OPTIMIZED
    stagnation, surge = _on_the_wire(response).trigger_evidences
    assert stagnation == TriggerEvidence(
        TriggerEvidenceSource.HIGH_STAGNATION,
        NOW,
        edge_id="e",
        metric_value=15.0,
        duration_min=5.0,
    )
    assert surge.source is TriggerEvidenceSource.SURGE


def _after_fires(count: int) -> DetectionState:
    return DetectionState(
        arc_watch_states=(STAGNATION_WATCH,),
        arc_retrigger_counts=(RetriggerEntry(E, count=count),),
    )


def test_fourth_consecutive_fire_on_the_same_arc_is_warned():
    response = handle_request(_combined_trigger_request(_after_fires(3)))

    assert response.verdict is Verdict.OPTIMIZED
    assert (
        Warning(WarningCode.RETRIGGER, (("edge_id", "e"), ("count", 4), ("threshold", 3)))
        in _on_the_wire(response).warnings
    )


def test_count_above_the_threshold_is_warned_while_it_lasts():
    state = replace(_after_fires(4), cooldown_until=NOW + timedelta(minutes=30))
    request = replace(_combined_trigger_request(state), observations=Observations(observed_at=NOW))

    response = handle_request(request)

    assert response.verdict is Verdict.SKIPPED_COOLDOWN
    assert (
        Warning(WarningCode.RETRIGGER, (("edge_id", "e"), ("count", 4), ("threshold", 3)))
        in _on_the_wire(response).warnings
    )


@pytest.mark.parametrize("fires_before", [0, 2])
def test_fires_up_to_the_threshold_are_not_warned(fires_before):
    response = handle_request(_combined_trigger_request(_after_fires(fires_before)))

    assert response.verdict is Verdict.OPTIMIZED
    assert all(item.code is not WarningCode.RETRIGGER for item in response.diagnostics.warnings)


def test_eta_taken_from_reference_values_is_recorded():
    request = _combined_trigger_request()
    request = replace(
        request,
        graph=replace(
            request.graph, edges=(replace(request.graph.edges[0], attribute_tags=("wide",)),)
        ),
        references=Reference(
            by_attribute_tag=(TagReference("wide", eta_typical=0.8, sample_count=5),)
        ),
    )

    response = handle_request(request)

    assert response.verdict is Verdict.OPTIMIZED
    assert _on_the_wire(response).fallbacks_applied == (
        FallbackRecord(
            FallbackKind.REFERENCE_USED,
            "flow sensitivity eta from attribute-tag reference values",
            ("e",),
        ),
    )


def test_eta_without_history_or_reference_falls_back_to_the_default():
    response = handle_request(_combined_trigger_request())

    assert [item.kind for item in _on_the_wire(response).fallbacks_applied] == [
        FallbackKind.DEFAULT_ETA_USED
    ]


def test_capped_trigger_zones_are_recorded(monkeypatch):
    def capped_optimize(*args, **kwargs):
        result = optimization_optimize(*args, **kwargs)
        return replace(result, solver_stats=replace(result.solver_stats, localization_capped=True))

    monkeypatch.setattr(handler_module, "optimize", capped_optimize)
    response = handle_request(_combined_trigger_request())

    assert response.verdict is Verdict.OPTIMIZED
    assert FallbackKind.LOCALIZATION_CAPPED in [
        item.kind for item in _on_the_wire(response).fallbacks_applied
    ]
