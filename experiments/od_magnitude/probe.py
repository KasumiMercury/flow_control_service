from __future__ import annotations

import json
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from contextlib import ExitStack
from dataclasses import replace
from itertools import pairwise
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "od_stability"))

import _harness as h

from flow_control.domain import element_state as es
from flow_control.domain.enums import ObservationType
from flow_control.domain.observations import ConfidenceFlag
from flow_control.optimization import optimizer
from flow_control.optimization.postprocess import DetourEmphasis
from flow_control.service import handler

OUT = Path(__file__).resolve().parent / "results"
CACHE = h.ROOT / "_devout" / "od_magnitude"
CLAMPS: list = []
STEADY = {"venue-steady-noise", "school-steady-noise"}


def _window_mean(edge, observations, history, kind="mean"):
    window = history.window_series_of(edge.edge_id)
    line = es._line(
        edge,
        observations,
        window.flow_samples if window is not None else (),
        observations.observed_at,
        5.0 if kind == "mean5" else es.DEFAULT_SURGE_WINDOW_MINUTE,
    )
    if not line:
        return None
    if kind != "ols" or len(line) < 2:
        return statistics.fmean(v for _, v in line)
    xs = [(t - observations.observed_at).total_seconds() for t, _ in line]
    ys = [v for _, v in line]
    if statistics.pvariance(xs) == 0.0:
        return statistics.fmean(ys)
    _, intercept = statistics.linear_regression(xs, ys)
    if intercept <= 0.0:
        CLAMPS.append(1)
    return max(0.0, intercept)


def _kind(parts, prefix):
    for suffix, kind in (("5", "mean5"), ("ols", "ols")):
        if prefix + suffix in parts:
            return kind
    return "mean" if prefix in parts else None


def _smoothed(graph, observations, history, counts, kind):
    current: dict = {}
    for f in observations.arc_flows:
        if f.confidence_flag != ConfidenceFlag.INVALID:
            current[f.edge_id] = current.get(f.edge_id, 0.0) + f.flow_rate
    scale = {}
    for edge in graph.enabled_edges():
        if edge.observation_type != ObservationType.VECTOR or edge.edge_id not in current:
            continue
        mean = _window_mean(edge, observations, history, kind)
        if mean is None:
            continue
        if current[edge.edge_id] > 0.0:
            scale[edge.edge_id] = mean / current[edge.edge_id]
        elif mean > 0.0:
            counts["zero_current"] += 1
    counts["edges"] += len(scale)
    return replace(
        observations,
        arc_flows=tuple(
            replace(f, flow_rate=f.flow_rate * scale[f.edge_id]) if f.edge_id in scale else f
            for f in observations.arc_flows
        ),
    )


def _window_flows(ctx, real, kind):
    def flows(observations, active_edge_ids):
        out = real(observations, active_edge_ids)
        graph, history = ctx["graph"], ctx["hist"]
        for edge in graph.enabled_edges():
            if edge.edge_id in out:
                mean = _window_mean(edge, observations, history, kind)
                if mean is not None:
                    out[edge.edge_id] = mean
        return out

    return flows


def _task(job):
    scenario, arm, seed, proposals = job
    cache = CACHE / f"{scenario}__{arm}__s{seed}__p{int(proposals)}.json"
    if cache.exists():
        return json.loads(cache.read_text())
    CLAMPS.clear()
    parts = set(arm.split("+"))
    ctx: dict = {}
    counts = {"edges": 0, "zero_current": 0}

    with ExitStack() as stack:
        od_kind = _kind(parts, "odwin")
        if od_kind:
            real_forecast = handler.forecast

            def forecast(graph, observations, history, *args, **kwargs):
                observations = _smoothed(graph, observations, history, counts, od_kind)
                return real_forecast(graph, observations, history, *args, **kwargs)

            stack.enter_context(mock.patch.object(handler, "forecast", forecast))

        def capture(real):
            def wrapped(graph, observations, forecast, detour, history, *args, **kwargs):
                ctx.update(graph=graph, hist=history)
                return real(graph, observations, forecast, detour, history, *args, **kwargs)

            return wrapped

        stack.enter_context(mock.patch.object(h, "optimize", capture(h.optimize)))
        stack.enter_context(mock.patch.object(handler, "optimize", capture(handler.optimize)))
        d_kind = _kind(parts, "win")
        if d_kind:
            stack.enter_context(
                mock.patch.object(
                    optimizer,
                    "_observed_edge_flows",
                    _window_flows(ctx, optimizer._observed_edge_flows, d_kind),
                )
            )
        if "off" in parts:
            stack.enter_context(
                mock.patch.object(
                    optimizer, "compute_detour_emphasis", return_value=DetourEmphasis()
                )
            )
        real_fc = handler.forecast
        resid: list = []

        def recording(*a, **k):
            out = real_fc(*a, **k)
            resid.append(out.reproduction_error)
            return out

        stack.enter_context(mock.patch.object(handler, "forecast", recording))
        harness_arm = "+".join(p for p in parts if p in h.SWITCHES) or "base"
        run = h.simulate(scenario, seed, harness_arm, proposals=proposals)

    metrics = h.run_metrics(run)
    fired = [c for c in run.cycles if c.fire_ri is not None]
    totals = [sum(c.od.values()) for c in run.cycles]
    truths = [sum(c.truth.values()) for c in run.cycles]
    steady = [(o, t) for o, t in zip(totals, truths, strict=True)]
    metrics.update(
        arm=arm,
        od_ratio=statistics.fmean(totals) / statistics.fmean(truths),
        od_cv=statistics.pstdev(totals) / statistics.fmean(totals) if any(totals) else None,
        od_err=statistics.fmean(abs(o - t) for o, t in steady) / statistics.fmean(truths),
        probe_ri=[c.probe_ri for c in run.cycles if c.probe_ri is not None],
        fire_ri=[c.fire_ri for c in run.cycles if c.fire_ri is not None],
        counts=counts | {"clamps": len(CLAMPS)},
        fire_oracle_ri_l1=h._mean(
            h.l1(a.fire_oracle_all, b.fire_oracle_all) for a, b in pairwise(fired)
        ),
        resid=statistics.fmean(resid) if resid else None,
        series=[
            {
                "t": c.t_min,
                "od": sum(c.od.values()),
                "truth": sum(c.truth.values()),
                "hallA": sum(v for k, v in c.od.items() if k.startswith("hallA>")),
                "hallA_truth": sum(v for k, v in c.truth.items() if k.startswith("hallA>")),
            }
            for c in run.cycles
        ],
    )
    CACHE.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(metrics))
    return metrics


def main() -> None:
    seeds = int(sys.argv[1])
    arms = sys.argv[2].split(",")
    scenarios = sys.argv[3].split(",")
    label = sys.argv[4]
    workers = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    jobs = [(s, a, k, s in STEADY) for s in scenarios for a in arms for k in range(seeds)]
    rows = []
    with ProcessPoolExecutor(max_workers=workers, initializer=h._silence_solver) as pool:
        futures = {pool.submit(_task, job): job for job in jobs}
        for index, future in enumerate(as_completed(futures), 1):
            rows.append(future.result())
            print(f"{index}/{len(jobs)} {futures[future]}", file=sys.stderr, flush=True)
    OUT.mkdir(exist_ok=True)
    (OUT / f"{label}.json").write_text(json.dumps(rows))


if __name__ == "__main__":
    main()
