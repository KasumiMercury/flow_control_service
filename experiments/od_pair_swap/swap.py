from __future__ import annotations

import json
import random
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from dataclasses import replace
from itertools import pairwise
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "od_stability"))
sys.path.insert(0, str(HERE.parent / "route_importance_stability"))

import _harness as h  # noqa: E402
from study import _nudged, _proposal  # noqa: E402

from devtools.timeline import catalog  # noqa: E402
from flow_control.domain.enums import NodeKind  # noqa: E402
from flow_control.domain.graph import EdgeID  # noqa: E402
from flow_control.domain.observations import ConfidenceFlag  # noqa: E402
from flow_control.service import handler  # noqa: E402

RESULTS = HERE / "results"
STEADY = ("venue-steady-noise", "venue-steady-dwell", "school-steady-noise")
FIRING = (
    "venue-persist-k1-per-report",
    "venue-persist-plateau",
    "venue-surge-ramp4",
    "venue-worsen-with-diversity-k1-per-report",
    "school-spread-k1-per-report",
    "school-relay-k1-per-report",
    "school-simultaneous-spread-k1-per-report",
    "ring-transfer",
)


PROBED = {*STEADY, "ring-transfer"}
WINDOW = {"ring-transfer": (10.0, 30.0)}


def _anchor_f6(stack: ExitStack) -> None:
    real = catalog.SCENARIOS

    def spec_with_anchor(scenario):
        first, *rest = scenario.spec.devices
        anchored = replace(first, anchors=(*first.anchors, "node:floor6_goal"))
        return replace(scenario, spec=replace(scenario.spec, devices=(anchored, *rest)))

    stack.enter_context(
        mock.patch.object(catalog, "SCENARIOS", {k: spec_with_anchor(v) for k, v in real.items()})
    )


def drop_anchor(stack: ExitStack, anchor: str) -> None:
    real = catalog.SCENARIOS

    def without(scenario):
        devices = tuple(
            replace(d, anchors=tuple(a for a in d.anchors if a != anchor))
            for d in scenario.spec.devices
        )
        return replace(scenario, spec=replace(scenario.spec, devices=devices))

    stack.enter_context(
        mock.patch.object(catalog, "SCENARIOS", {k: without(v) for k, v in real.items()})
    )


def _toggled(prev: dict[str, float], cur: dict[str, float]) -> dict[str, float]:
    return {k: cur[k] for k in cur.keys() - prev.keys()} | {
        k: -prev[k] for k in prev.keys() - cur.keys()
    }


def _od(forecast_result) -> dict[str, float]:
    return {f"{x.origin.value}>{x.destination.value}": x.demand for x in forecast_result.od_matrix}


def _swap(prev: dict[str, float], cur: dict[str, float]) -> float:
    return sum(cur[k] for k in cur.keys() - prev.keys()) + sum(
        prev[k] for k in prev.keys() - cur.keys()
    )


def _reverted(prev: dict[str, float], cur: dict[str, float]) -> dict[str, float]:
    kept = {k: v for k, v in cur.items() if k in prev}
    return kept | {k: v for k, v in prev.items() if k not in cur}


def _mixed_docc(graph, observations) -> float:
    mixed = {n.node_id for n in graph.enabled_nodes() if n.kind == NodeKind.GOAL_TRANSIT_MIXED}
    return sum(
        abs(o.occupancy_delta)
        for o in observations.node_occupancies
        if o.node_id in mixed
        and o.confidence_flag != ConfidenceFlag.INVALID
        and o.occupancy_delta is not None
    )


def _mean(values) -> float | None:
    kept = [v for v in values if v is not None]
    return statistics.fmean(kept) if kept else None


def _task(job: tuple[str, int, str]) -> dict:
    scenario, seed, arm = job
    rng = random.Random(seed)
    seen: dict = {}
    calls: list[dict] = []

    def counterfactual(real, args, kwargs, kind):
        observed_at = args[1].observed_at
        cur = _od(args[2])
        if seen.get(observed_at, {}).get("od") != cur:
            return real(*args, **kwargs)
        earlier = [t for t in seen if t < observed_at]
        first = real(*args, **kwargs)
        if not earlier:
            return first
        prev = seen[max(earlier)]["od"]

        def again(forecast_result):
            return real(*args[:2], forecast_result, *args[3:], **kwargs)

        reverted = again(replace(args[2], od_matrix=h._od_tuple(_reverted(prev, cur))))
        nudged = again(_nudged(args[2], rng))
        calls.append(
            {
                "kind": kind,
                "t": h.minute_of(args[1]),
                "od_total": sum(cur.values()),
                "swap": _swap(prev, cur),
                "pairs_changed": prev.keys() != cur.keys(),
                "toggled": _toggled(prev, cur),
                "revert_l1": h.l1(h._ri(first), h._ri(reverted)),
                "nudge_l1": h.l1(h._ri(first), h._ri(nudged)),
                "revert_changed": _proposal(first) != _proposal(reverted),
                "nudge_changed": _proposal(first) != _proposal(nudged),
                "proposal": [list(map(list, _proposal(first)))],
                "reverted_proposal": [list(map(list, _proposal(reverted)))],
            }
        )
        return first

    with ExitStack() as stack:
        real_forecast, real_opt, real_probe_opt = handler.forecast, handler.optimize, h.optimize

        def forecast(graph, observations, *args, **kwargs):
            result = real_forecast(graph, observations, *args, **kwargs)
            seen[observations.observed_at] = {
                "od": _od(result),
                "docc": _mixed_docc(graph, observations),
            }
            return result

        stack.enter_context(mock.patch.object(handler, "forecast", forecast))
        stack.enter_context(
            mock.patch.object(
                handler,
                "optimize",
                lambda *a, **k: counterfactual(real_opt, a, k, "fire"),
            )
        )
        stack.enter_context(
            mock.patch.object(
                h, "optimize", lambda *a, **k: counterfactual(real_probe_opt, a, k, "probe")
            )
        )
        if "anchor_f6" in arm.split("+"):
            _anchor_f6(stack)
        if "no_n3" in arm.split("+"):
            drop_anchor(stack, "node:n3")
        stack.enter_context(
            mock.patch.object(
                h, "PROBE_TRIGGER", h.PROBE_TRIGGER | {"closed-ring": (EdgeID("e0"),)}
            )
        )
        stack.enter_context(
            mock.patch.object(h, "PROPOSAL_WINDOW_MIN", WINDOW.get(scenario, h.PROPOSAL_WINDOW_MIN))
        )
        base_arm = "+".join(a for a in arm.split("+") if a not in ("anchor_f6", "no_n3")) or "base"
        run = h.simulate(scenario, seed, base_arm, proposals=scenario in PROBED)

    cycles = run.cycles
    pairs = list(pairwise(cycles))
    docc = [v["docc"] for _, v in sorted(seen.items())]
    presence: dict[str, list[float]] = {}
    for c in cycles:
        for k, v in c.od.items():
            presence.setdefault(k, []).append(v)
    fires = [c for c in cycles if c.fire_ri is not None]
    fire_calls = [c for c in calls if c["kind"] == "fire"]
    probe_calls = [c for c in calls if c["kind"] == "probe"]
    truth_in = _mean(
        sum(v for k, v in c.truth.items() if k not in run.boundary_pairs) for c in cycles
    )

    def decisions(group: list[dict]) -> dict:
        return {
            "n": len(group),
            "swap": _mean(c["swap"] for c in group),
            "od_total": _mean(c["od_total"] for c in group),
            "with_swap": _mean(float(c["pairs_changed"]) for c in group),
            "revert_l1": _mean(c["revert_l1"] for c in group),
            "nudge_l1": _mean(c["nudge_l1"] for c in group),
            "revert_changed": _mean(float(c["revert_changed"]) for c in group),
            "nudge_changed": _mean(float(c["nudge_changed"]) for c in group),
        }

    swap_by_pair: dict[str, float] = {}
    for a, b in pairs:
        for k, v in _toggled(a.od, b.od).items():
            swap_by_pair[k] = swap_by_pair.get(k, 0.0) + abs(v) / len(pairs)
    return {
        "scenario": scenario,
        "seed": seed,
        "arm": arm,
        "swap_by_pair": swap_by_pair,
        "calls": calls,
        "cycles": len(cycles),
        "od_total": _mean(sum(c.od.values()) for c in cycles),
        "truth_total": _mean(sum(c.truth.values()) for c in cycles),
        "truth_in": truth_in,
        "set_change": _mean(float(a.od.keys() != b.od.keys()) for a, b in pairs),
        "swap": _mean(_swap(a.od, b.od) for a, b in pairs),
        "churn": _mean(h.l1(a.od, b.od) for a, b in pairs),
        "docc": _mean(docc),
        "pairs": {
            k: {"presence": len(v) / len(cycles), "mean": statistics.fmean(v)}
            for k, v in sorted(presence.items())
        },
        "probe": decisions(probe_calls),
        "fire": decisions(fire_calls),
        "probe_ri_l1": _mean(h.l1(a.probe_ri, b.probe_ri) for a, b in pairs),
        "probe_vs_oracle": _mean(h.l1(c.probe_ri, c.probe_oracle_all) for c in cycles),
        "probe_oracle_ri_l1": _mean(h.l1(a.probe_oracle_all, b.probe_oracle_all) for a, b in pairs),
        "fire_ri_l1": _mean(h.l1(a.fire_ri, b.fire_ri) for a, b in pairwise(fires)),
        "fire_oracle_ri_l1": _mean(
            h.l1(a.fire_oracle_all, b.fire_oracle_all) for a, b in pairwise(fires)
        ),
        "fire_proposal_changes": _mean(
            float(a["proposal"] != b["proposal"]) for a, b in pairwise(fire_calls)
        ),
        "fire_times": run.fires,
    }


def main() -> None:
    seeds = int(sys.argv[1])
    scenarios = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else [*STEADY, *FIRING]
    arms = sys.argv[3].split(",") if len(sys.argv) > 3 else ["base"]
    label = sys.argv[4] if len(sys.argv) > 4 else "swap"
    jobs = [(s, seed, a) for s in scenarios for a in arms for seed in range(seeds)]
    with ProcessPoolExecutor(max_workers=8, initializer=h._silence_solver) as pool:
        rows = list(pool.map(_task, jobs))
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / f"{label}.json").write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main()
