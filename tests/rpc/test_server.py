import asyncio
import json
import logging
import threading
import time
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from dataclasses import dataclass, field, replace
from datetime import UTC, datetime
from typing import cast

import grpc
import pytest
from grpc_health.v1 import health_pb2

import flow_control.rpc.server as server
from flow_control.detection.state import DetectionState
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
from flow_control.domain.observations import ArcFlow, Observations
from flow_control.domain.references import Reference
from flow_control.rpc import codec
from flow_control.rpc.generated.tolo.flow.v1 import flow_pb2 as pb
from flow_control.service.config import ResolvedConfig
from flow_control.service.context import TenantContext
from flow_control.service.handler import DEFAULT_GRAPH_SIZE_LIMIT, GraphSizeLimit
from flow_control.service.messages import Request, Response
from flow_control.service.verdict import Verdict

type _Optimize = grpc.aio.UnaryUnaryMultiCallable[pb.OptimizeRequest, pb.OptimizeResponse]


@asynccontextmanager
async def _serve(
    settings: server.ServerSettings,
) -> AsyncGenerator[tuple[_Optimize, grpc.aio.Channel]]:
    pool = server._ExecutionPool()
    grpc_server = server.create_server(settings, pool)
    port = grpc_server.add_insecure_port("127.0.0.1:0")
    await grpc_server.start()
    try:
        async with grpc.aio.insecure_channel(f"127.0.0.1:{port}") as channel:
            yield (
                channel.unary_unary(
                    f"/{server.SERVICE_NAME}/Optimize",
                    request_serializer=pb.OptimizeRequest.SerializeToString,
                    response_deserializer=pb.OptimizeResponse.FromString,
                ),
                channel,
            )
    finally:
        await grpc_server.stop(None)
        await asyncio.to_thread(pool.shutdown)


async def _status(
    call: grpc.aio.UnaryUnaryCall[pb.OptimizeRequest, pb.OptimizeResponse],
) -> grpc.StatusCode:
    with pytest.raises(grpc.aio.AioRpcError) as error:
        _ = await call
    return error.value.code()


def _request() -> Request:
    now = datetime.now(UTC)
    return Request(
        request_id="r1",
        tenant_context=TenantContext(tenant_id="t1"),
        graph=Graph(
            nodes=(
                Node(
                    NodeID("n1"),
                    NodeKind.GOAL,
                    True,
                    boundary=Boundary(BoundaryDirection.ENTRY_AND_EXIT, active=True),
                ),
                Node(NodeID("n2"), NodeKind.TRANSIT_ONLY, True),
            ),
            edges=(
                Edge(
                    EdgeID("e1"),
                    NodeID("n1"),
                    NodeID("n2"),
                    DirectionConstraint.BIDIRECTIONAL_PRIOR,
                    CurrentDirection.A_TO_B,
                    True,
                    ObservationType.VECTOR,
                ),
            ),
        ),
        observations=Observations(observed_at=now),
        history_digest=HistoryDigest(),
        detection_state=DetectionState(),
        references=Reference(),
        config=ResolvedConfig(),
        server_time=now,
    )


def _fake_decode(_: pb.OptimizeRequest) -> object:
    return object()


def _fake_encode(_: Response) -> pb.OptimizeResponse:
    return pb.OptimizeResponse(request_id="r1")


@dataclass
class _Worker:
    settings: server.ServerSettings
    released: threading.Event = field(default_factory=threading.Event)
    started: threading.Event = field(default_factory=threading.Event)
    finished: threading.Event = field(default_factory=threading.Event)
    runs: int = 0


def _blocked_worker(monkeypatch: pytest.MonkeyPatch, max_execution_sec: float) -> _Worker:
    worker = _Worker(server.ServerSettings(max_execution_sec=max_execution_sec))
    response = Response(
        request_id="r1",
        verdict=Verdict.SKIPPED_NO_TRIGGER,
        updated_detection_state=DetectionState(),
    )

    def handle(
        _: object,
        *,
        deadline: float | None = None,
        graph_size_limit: GraphSizeLimit = DEFAULT_GRAPH_SIZE_LIMIT,
    ) -> Response:
        del deadline, graph_size_limit
        worker.runs += 1
        worker.started.set()
        try:
            _ = worker.released.wait(1)
            return response
        finally:
            worker.finished.set()

    monkeypatch.setattr(server, "decode_request", _fake_decode)
    monkeypatch.setattr(server, "handle_request", handle)
    monkeypatch.setattr(server, "encode_response", _fake_encode)
    return worker


def test_waiting_request_runs_after_running_request_finishes(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    async def run() -> None:
        worker = _blocked_worker(monkeypatch, 5.0)
        try:
            async with _serve(worker.settings) as (optimize, _):
                first = optimize(pb.OptimizeRequest())
                assert await asyncio.to_thread(worker.started.wait, 1)
                second = optimize(pb.OptimizeRequest())
                await asyncio.sleep(0.2)
                assert not second.done()
                assert worker.runs == 1

                worker.released.set()
                assert (await first).request_id == "r1"
                assert (await second).request_id == "r1"
                assert worker.runs == 2
        finally:
            worker.released.set()

    asyncio.run(run())


def test_request_whose_deadline_passes_while_waiting_never_runs(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    async def run() -> None:
        worker = _blocked_worker(monkeypatch, 5.0)
        try:
            async with _serve(worker.settings) as (optimize, _):
                first = optimize(pb.OptimizeRequest())
                assert await asyncio.to_thread(worker.started.wait, 1)
                assert await _status(optimize(pb.OptimizeRequest(), timeout=0.1)) == (
                    grpc.StatusCode.DEADLINE_EXCEEDED
                )

                worker.released.set()
                assert (await first).request_id == "r1"
                assert (await optimize(pb.OptimizeRequest())).request_id == "r1"
                assert worker.runs == 2
        finally:
            worker.released.set()

    asyncio.run(run())


def test_cancelled_waiting_request_never_runs_nor_blocks_later_requests(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    async def run() -> None:
        worker = _blocked_worker(monkeypatch, 5.0)
        try:
            async with _serve(worker.settings) as (optimize, _):
                first = optimize(pb.OptimizeRequest())
                assert await asyncio.to_thread(worker.started.wait, 1)
                waiting = optimize(pb.OptimizeRequest())
                await asyncio.sleep(0.2)
                _ = waiting.cancel()
                await asyncio.sleep(0.2)

                worker.released.set()
                assert (await first).request_id == "r1"
                assert (await optimize(pb.OptimizeRequest())).request_id == "r1"
                assert worker.runs == 2
        finally:
            worker.released.set()

    asyncio.run(run())


def test_timeout_keeps_single_executor_slot_until_worker_finishes(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    async def run() -> None:
        worker = _blocked_worker(monkeypatch, 0.05)
        try:
            async with _serve(worker.settings) as (optimize, _):
                assert await _status(optimize(pb.OptimizeRequest())) == (
                    grpc.StatusCode.DEADLINE_EXCEEDED
                )
                assert worker.started.is_set()
                assert await _status(optimize(pb.OptimizeRequest())) == (
                    grpc.StatusCode.DEADLINE_EXCEEDED
                )
                assert not worker.finished.is_set()

                worker.released.set()
                assert await asyncio.to_thread(worker.finished.wait, 1)
                result = await optimize(pb.OptimizeRequest())
                assert result.request_id == "r1"
                assert worker.runs == 2
        finally:
            worker.released.set()

    asyncio.run(run())


def test_worker_does_not_start_a_request_whose_deadline_has_passed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    worker = _blocked_worker(monkeypatch, 5.0)
    service = server.FlowControlService(server._ExecutionPool(), 5.0, DEFAULT_GRAPH_SIZE_LIMIT)

    with pytest.raises(TimeoutError):
        _ = service._run(pb.OptimizeRequest(), time.monotonic())
    assert worker.runs == 0


def test_client_deadline_bounds_execution(monkeypatch: pytest.MonkeyPatch) -> None:
    async def run() -> None:
        worker = _blocked_worker(monkeypatch, 60.0)
        try:
            async with _serve(worker.settings) as (optimize, _):
                status = await asyncio.wait_for(
                    _status(optimize(pb.OptimizeRequest(), timeout=0.05)), 2
                )
                assert status == grpc.StatusCode.DEADLINE_EXCEEDED
        finally:
            worker.released.set()

    asyncio.run(run())


def test_cancel_keeps_single_executor_slot_until_worker_finishes(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    async def run() -> None:
        worker = _blocked_worker(monkeypatch, 5.0)
        try:
            async with _serve(worker.settings) as (optimize, _):
                call = optimize(pb.OptimizeRequest())
                assert await asyncio.to_thread(worker.started.wait, 1)
                _ = call.cancel()
                assert not worker.finished.is_set()

                assert await _status(optimize(pb.OptimizeRequest(), timeout=0.1)) == (
                    grpc.StatusCode.DEADLINE_EXCEEDED
                )
                assert not worker.finished.is_set()
                assert worker.runs == 1

                worker.released.set()
                assert await asyncio.to_thread(worker.finished.wait, 1)
        finally:
            worker.released.set()

    asyncio.run(run())


def test_message_limit_stops_before_decode(monkeypatch: pytest.MonkeyPatch) -> None:
    async def run() -> None:
        def decode(_: pb.OptimizeRequest) -> object:
            pytest.fail("decoded oversized message")

        monkeypatch.setattr(server, "decode_request", decode)
        async with _serve(server.ServerSettings(max_request_bytes=1)) as (optimize, _):
            status = await _status(optimize(pb.OptimizeRequest(request_id="12")))
        assert status == grpc.StatusCode.RESOURCE_EXHAUSTED

    asyncio.run(run())


def test_optimize_over_grpc() -> None:
    async def run() -> None:
        request = codec.encode_request(_request(), event_id="event-1")
        async with _serve(server.ServerSettings()) as (optimize, _):
            response = await optimize(request)
        assert response.request_id == "r1"

    asyncio.run(run())


def _rejection(request: pb.OptimizeRequest) -> tuple[grpc.StatusCode, str | None]:
    async def run() -> tuple[grpc.StatusCode, str | None]:
        async with _serve(server.ServerSettings()) as (optimize, _):
            with pytest.raises(grpc.aio.AioRpcError) as error:
                _ = await optimize(request)
        return error.value.code(), error.value.details()

    return asyncio.run(run())


def test_rejection_names_the_observation_edge_missing_from_the_graph(
    caplog: pytest.LogCaptureFixture,
) -> None:
    now = datetime.now(UTC)
    observations = Observations(
        observed_at=now, arc_flows=(ArcFlow(EdgeID("e1"), FlowDirection.A_TO_B, 1.0),)
    )
    request = codec.encode_request(
        replace(_request(), observations=observations), event_id="event-1"
    )
    request.observations.arc_flows[0].edge_id = "e9"

    with caplog.at_level(logging.WARNING, logger="flow_control.rpc"):
        status, details = _rejection(request)

    assert status == grpc.StatusCode.INVALID_ARGUMENT
    assert details == "invalid optimization request: unknown observation edge: e9"
    logged = [cast(dict[str, object], json.loads(record.getMessage())) for record in caplog.records]
    assert [
        (entry["request_id"], entry["event_id"], entry["cause"])
        for entry in logged
        if entry.get("event") == "rpc_rejected"
    ] == [("r1", "event-1", "unknown observation edge: e9")]


def test_rejection_names_the_event_node_missing_from_the_graph() -> None:
    event = Event(kind=EventKind.DISABLE, target_id="node:n1", occurred_at=datetime.now(UTC))
    request = codec.encode_request(replace(_request(), events=(event,)), event_id="event-1")
    request.events[0].target_id = "node:n9"

    status, details = _rejection(request)

    assert status == grpc.StatusCode.INVALID_ARGUMENT
    assert details == "invalid optimization request: unknown event node: node:n9"


def test_rejection_detail_is_capped_for_a_huge_id() -> None:
    now = datetime.now(UTC)
    observations = Observations(
        observed_at=now, arc_flows=(ArcFlow(EdgeID("e1"), FlowDirection.A_TO_B, 1.0),)
    )
    request = codec.encode_request(
        replace(_request(), observations=observations), event_id="event-1"
    )
    request.observations.arc_flows[0].edge_id = "x" * 100_000

    status, details = _rejection(request)

    assert status == grpc.StatusCode.INVALID_ARGUMENT
    assert details is not None
    assert details.startswith("invalid optimization request: unknown observation edge: xxx")
    assert len(details) <= len("invalid optimization request: ") + server.MAX_REJECTION_CAUSE_CHARS


def test_optimize_over_grpc_applies_configured_graph_size_limit() -> None:
    async def run() -> None:
        nodes = tuple(Node(NodeID(f"n{i}"), NodeKind.GOAL, True) for i in range(21))
        request = codec.encode_request(
            replace(_request(), graph=Graph(nodes=nodes)), event_id="event-1"
        )
        async with _serve(server.ServerSettings()) as (optimize, _):
            default_response = await optimize(request)
        settings = server.ServerSettings(graph_size_limit=GraphSizeLimit(nodes=21, edges=100))
        async with _serve(settings) as (optimize, _):
            raised_response = await optimize(request)
        assert default_response.verdict == pb.VERDICT_ERROR_SIZE_EXCEEDED
        assert raised_response.verdict != pb.VERDICT_ERROR_SIZE_EXCEEDED

    asyncio.run(run())


def test_settings_default_graph_size_limit_when_env_is_unset() -> None:
    assert server.ServerSettings.from_env({}).graph_size_limit == DEFAULT_GRAPH_SIZE_LIMIT


def test_settings_read_graph_size_limit_from_env() -> None:
    settings = server.ServerSettings.from_env(
        {"TOLO_GRAPH_MAX_NODES": "50", "TOLO_GRAPH_MAX_EDGES": "150"}
    )

    assert settings.graph_size_limit == GraphSizeLimit(nodes=50, edges=150)


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("TOLO_GRAPH_MAX_NODES", "0"),
        ("TOLO_GRAPH_MAX_NODES", "many"),
        ("TOLO_GRAPH_MAX_EDGES", "0"),
        ("TOLO_GRAPH_MAX_EDGES", "1.5"),
    ],
)
def test_settings_reject_invalid_graph_size_limit(name: str, value: str) -> None:
    with pytest.raises(ValueError, match=name):
        _ = server.ServerSettings.from_env({name: value})


def test_health_reports_serving() -> None:
    async def run() -> None:
        async with _serve(server.ServerSettings()) as (_, channel):
            check = channel.unary_unary(
                "/grpc.health.v1.Health/Check",
                request_serializer=health_pb2.HealthCheckRequest.SerializeToString,
                response_deserializer=health_pb2.HealthCheckResponse.FromString,
            )
            response = await check(health_pb2.HealthCheckRequest())
        assert response == health_pb2.HealthCheckResponse(status="SERVING")

    asyncio.run(run())
