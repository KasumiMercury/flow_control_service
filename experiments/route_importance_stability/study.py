from __future__ import annotations

import json
import random
import statistics
import sys
from collections import Counter
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from dataclasses import replace
from itertools import pairwise
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "od_stability"))

import _harness as h

from devtools.timeline import runner
from flow_control.optimization import model, optimizer
from flow_control.optimization.postprocess import DetourEmphasis
from flow_control.service import handler

RESULTS = Path(__file__).resolve().parent / "results"
SCENARIOS = {
    "venue-steady-noise": True,
    "school-steady-noise": True,
    "venue-growth-with-diversity": False,
    "venue-worsen-with-diversity": False,
    "venue-persist-k1-per-report": False,
    "venue-persist-plateau": False,
}


def _clean(stack: ExitStack) -> None:
    original = runner.simulate
    stack.enter_context(
        mock.patch.object(runner, "simulate", lambda spec: original(replace(spec, noise=None)))
    )


def _no_emphasis(stack: ExitStack) -> None:
    stack.enter_context(
        mock.patch.object(optimizer, "compute_detour_emphasis", return_value=DetourEmphasis())
    )


def _no_spread(stack: ExitStack) -> None:
    real = handler._optimization_config
    stack.enter_context(
        mock.patch.object(
            handler,
            "_optimization_config",
            lambda config: replace(real(config), congestion_increment=0.0),
        )
    )


def _no_tiebreak(stack: ExitStack) -> None:
    stack.enter_context(mock.patch.object(model, "_TIE_BREAK_STEP", 0.0))


def _quadratic(stack: ExitStack) -> None:
    real = model.build_assignment_lp

    def quadratic(arc_model, inputs, commodities, *, congestion_increment: float = 0.0, **kwargs):
        built = real(arc_model, inputs, commodities, **kwargs)
        total = sum(k.demand for k in commodities)
        if congestion_increment <= 0.0 or built.f is None or total <= 0.0:
            return built
        arcs = built.f.coords["arc"].to_index()
        g = built.model.add_variables(lower=0.0, coords=[arcs], name="g")
        built.model.add_constraints(g - built.f.sum("k") == 0)
        built.model.add_objective(
            built.f.sum() + (congestion_increment / total) * (g * g).sum(), overwrite=True
        )
        return built

    stack.enter_context(mock.patch.object(optimizer, "build_assignment_lp", quadratic))


ARMS: dict[str, Callable[[ExitStack], None]] = {
    "clean": _clean,
    "no_emphasis": _no_emphasis,
    "no_spread": _no_spread,
    "no_tiebreak": _no_tiebreak,
    "quadratic": _quadratic,
}


def _nudged(forecast_result, rng):
    return replace(
        forecast_result,
        od_matrix=tuple(
            replace(od, demand=od.demand * (1.0 + rng.uniform(-1e-3, 1e-3)))
            for od in forecast_result.od_matrix
        ),
    )


def _path(result) -> str:
    report = result.constraint_report
    if report.lp_fallback is not None:
        return report.lp_fallback.value
    if report.relaxed_capacity_hints:
        return "RELAXED_HINTS"
    return result.optimization_result.solver_status.value


def _magnitude(ri: dict[str, float] | None) -> dict[str, float] | None:
    if ri is None:
        return None
    out: dict[str, float] = {}
    for key, value in ri.items():
        edge = key.rsplit(":", 1)[0]
        out[edge] = out.get(edge, 0.0) + value
    return out


def _flips(a: dict[str, float] | None, b: dict[str, float] | None) -> int | None:
    if a is None or b is None:
        return None
    da, db = _dominant(a), _dominant(b)
    return sum(1 for e in da.keys() & db.keys() if da[e] != db[e])


def _dominant(ri: dict[str, float]) -> dict[str, str]:
    out: dict[str, str] = {}
    for key, value in sorted(ri.items(), key=lambda item: item[1]):
        if value > 0.0:
            out[key.rsplit(":", 1)[0]] = key
    return out


def _proposal(result) -> tuple:
    opt = result.optimization_result
    return (
        tuple(sorted((p.edge_id.value, p.action.value) for p in opt.restriction_proposal)),
        tuple(
            sorted(
                (d.edge_id.value, d.change_type.value)
                for d in opt.direction_proposal
                if d.change_type.value != "KEEP"
            )
        ),
        tuple(e.value for e in result.constraint_report.relaxed_capacity_hints),
    )


def _mean(values) -> float | None:
    kept = [v for v in values if v is not None]
    return statistics.fmean(kept) if kept else None


def _task(job: tuple[str, str, int]) -> dict:
    scenario, arm, seed = job
    log: list[dict] = []
    rng = random.Random(seed)
    with ExitStack() as stack:
        for name in filter(None, arm.split("+")):
            if name != "base":
                ARMS[name](stack)
        real = handler.optimize

        proposals: list[tuple] = []

        def wrapped(*args, **kwargs):
            first = real(*args, **kwargs)
            nudged = real(*args[:2], _nudged(args[2], rng), *args[3:], **kwargs)
            log.append({"nudge_l1": h.l1(h._ri(first), h._ri(nudged)), "path": _path(first)})
            return first

        def fired(*args, **kwargs):
            result = wrapped(*args, **kwargs)
            proposals.append(_proposal(result))
            return result

        stack.enter_context(mock.patch.object(handler, "optimize", fired))
        stack.enter_context(mock.patch.object(h, "optimize", wrapped))
        run = h.simulate(scenario, seed, "base", proposals=SCENARIOS[scenario])
    metrics = h.run_metrics(run)
    fires = [c for c in run.cycles if c.fire_ri is not None]
    return {
        "scenario": scenario,
        "arm": arm,
        "seed": seed,
        "fires": len(fires),
        "probe_ri_l1": metrics["probe_ri_l1"],
        "oracle_ri_l1": metrics["oracle_all_ri_l1"],
        "probe_vs_oracle": metrics["probe_vs_oracle_all"],
        "fire_ri_l1": metrics["fire_ri_l1"],
        "fire_oracle_ri_l1": _mean(
            h.l1(a.fire_oracle_all, b.fire_oracle_all) for a, b in pairwise(fires)
        ),
        "fire_vs_oracle": metrics["fire_vs_oracle_all"],
        "probe_mag_l1": _mean(
            h.l1(_magnitude(a.probe_ri), _magnitude(b.probe_ri)) for a, b in pairwise(run.cycles)
        ),
        "probe_flips": _mean(_flips(a.probe_ri, b.probe_ri) for a, b in pairwise(run.cycles)),
        "fire_mag_l1": _mean(
            h.l1(_magnitude(a.fire_ri), _magnitude(b.fire_ri)) for a, b in pairwise(fires)
        ),
        "fire_flips": _mean(_flips(a.fire_ri, b.fire_ri) for a, b in pairwise(fires)),
        "oracle_mag_l1": _mean(
            h.l1(_magnitude(a.probe_oracle_all), _magnitude(b.probe_oracle_all))
            for a, b in pairwise(run.cycles)
        ),
        "oracle_flips": _mean(
            _flips(a.probe_oracle_all, b.probe_oracle_all) for a, b in pairwise(run.cycles)
        ),
        "proposal_changes": _mean(float(a != b) for a, b in pairwise(proposals)),
        "proposals": [list(map(list, p)) for p in proposals],
        "fire_directions": metrics["fire_directions"],
        "nudge_l1_mean": _mean(e["nudge_l1"] for e in log),
        "nudge_jumps": sum(1 for e in log if e["nudge_l1"] > 0.05) / max(1, len(log)),
        "paths": dict(Counter(e["path"] for e in log)),
        "fire_times": run.fires,
    }


KEYS = (
    "probe_ri_l1",
    "probe_mag_l1",
    "probe_flips",
    "oracle_ri_l1",
    "oracle_mag_l1",
    "oracle_flips",
    "probe_vs_oracle",
    "fire_ri_l1",
    "fire_mag_l1",
    "fire_flips",
    "fire_oracle_ri_l1",
    "fire_vs_oracle",
    "fire_directions",
    "proposal_changes",
    "nudge_l1_mean",
    "nudge_jumps",
)


def main() -> None:
    seeds = int(sys.argv[1])
    arms = sys.argv[2].split(",")
    scenarios = sys.argv[3].split(",") if len(sys.argv) > 3 and sys.argv[3] else list(SCENARIOS)
    label = sys.argv[4] if len(sys.argv) > 4 else "study"
    jobs = [(s, a, seed) for s in scenarios for a in arms for seed in range(seeds)]
    with ProcessPoolExecutor(max_workers=8, initializer=h._silence_solver) as pool:
        rows = list(pool.map(_task, jobs))
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / f"{label}.json").write_text(json.dumps(rows, indent=1))
    lines = ["| scenario | arm | " + " | ".join(KEYS) + " |", "|" + "---|" * (len(KEYS) + 2)]
    for s in scenarios:
        for a in arms:
            group = [r for r in rows if r["scenario"] == s and r["arm"] == a]
            cells = [_mean(r[k] for r in group) for k in KEYS]
            lines.append(
                f"| {s} | {a} | "
                + " | ".join("-" if c is None else f"{c:.2f}" for c in cells)
                + " |"
            )
    table = "\n".join(lines)
    (RESULTS / f"{label}.md").write_text(table + "\n")
    print(table, file=sys.stderr)


if __name__ == "__main__":
    main()
