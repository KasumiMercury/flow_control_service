from __future__ import annotations

import json
import random
import statistics
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "od_stability"))

import _harness as h

from flow_control.service import handler

RESULTS = Path(__file__).resolve().parent / "results"
JOBS = [
    ("venue-steady-noise", True),
    ("school-steady-noise", True),
    ("venue-growth-with-diversity", False),
    ("venue-persist-k1-per-report", False),
]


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


def _task(job: tuple[str, bool, int]) -> dict:
    scenario, proposals, seed = job
    real = handler.optimize
    log: list[dict] = []
    rng = random.Random(seed)

    def wrapped(*args, **kwargs):
        first = real(*args, **kwargs)
        again = real(*args, **kwargs)
        nudged_args = (*args[:2], _nudged(args[2], rng), *args[3:])
        nudged = real(*nudged_args, **kwargs)
        ri = h._ri(first)
        log.append(
            {
                "repeat_l1": h.l1(ri, h._ri(again)),
                "nudge_l1": h.l1(ri, h._ri(nudged)),
                "od_total": sum(od.demand for od in args[2].od_matrix),
                "path": _path(first),
                "nudged_path": _path(nudged),
            }
        )
        return first

    with mock.patch.object(handler, "optimize", wrapped), mock.patch.object(h, "optimize", wrapped):
        run = h.simulate(scenario, seed, "base", proposals=proposals)
    metrics = h.run_metrics(run)
    keep = (
        "probe_ri_l1",
        "oracle_all_ri_l1",
        "fire_ri_l1",
        "fire_vs_oracle_all",
        "probe_vs_oracle_all",
    )
    return {
        "scenario": scenario,
        "seed": seed,
        **{k: metrics[k] for k in keep},
        "calls": len(log),
        "repeat_l1_max": max((e["repeat_l1"] for e in log), default=None),
        "nudge_l1_mean": statistics.fmean(e["nudge_l1"] for e in log) if log else None,
        "nudge_l1_max": max((e["nudge_l1"] for e in log), default=None),
        "nudge_jumps": sum(1 for e in log if e["nudge_l1"] > 0.01),
        "paths": dict(Counter(e["path"] for e in log)),
        "path_flips": sum(1 for e in log if e["path"] != e["nudged_path"]),
    }


def main() -> None:
    seeds = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    jobs = [(s, p, seed) for s, p in JOBS for seed in range(seeds)]
    with ProcessPoolExecutor(max_workers=8, initializer=h._silence_solver) as pool:
        rows = list(pool.map(_task, jobs))
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "diagnose.json").write_text(json.dumps(rows, indent=1))
    for row in rows:
        print(
            json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items()}),
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()
