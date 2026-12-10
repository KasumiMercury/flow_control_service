from __future__ import annotations

import json
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "od_stability"))

import _harness as h

from flow_control.domain.observations import ConfidenceFlag
from flow_control.service import handler

OUT = Path(__file__).resolve().parent / "results"
ENTRY = {"venue": "e_in_j1", "school": "e_entrance_hall_f1"}
SAMPLE = {"venue": "e_j1_hallA", "school": "e_north_stairs_f5_6"}


def _line(observations, edge_id):
    return sum(
        f.flow_rate
        for f in observations.arc_flows
        if f.edge_id.value == edge_id and f.confidence_flag != ConfidenceFlag.INVALID
    )


def _task(job):
    scenario, arm, seed = job
    spec = h.catalog.SCENARIOS[scenario].run_spec(seed)
    by_time: dict = {}
    real = handler.forecast

    def recording(graph, observations, *args, **kwargs):
        result = real(graph, observations, *args, **kwargs)
        by_time[observations.observed_at] = {
            "t": h.minute_of(observations),
            "od_total": sum(o.demand for o in result.od_matrix),
            "pairs": len(result.od_matrix),
            "entry": _line(observations, ENTRY[spec.preset]),
            "sample": _line(observations, SAMPLE[spec.preset]),
            "resid": result.reproduction_error,
            "prod": {d.node_id.value: d.production for d in result.node_demand if d.production},
            "stay": {d.node_id.value: d.staying for d in result.node_demand if d.staying},
            "modes": sorted({r.mode.value for r in result.estimation_resolution}),
        }
        return result

    with mock.patch.object(handler, "forecast", recording):
        run = h.simulate(scenario, seed, arm, proposals=False)
    rows = []
    for cycle in run.cycles:
        row = next(v for v in by_time.values() if abs(v["t"] - cycle.t_min) < 1e-9)
        row["truth_total"] = sum(cycle.truth.values())
        rows.append(row)
    return {"scenario": scenario, "arm": arm, "seed": seed, "fires": run.fires, "cycles": rows}


def _cv(values):
    mean = statistics.fmean(values)
    return statistics.pstdev(values) / mean if mean > 1e-9 else None


def _corr(a, b):
    return statistics.correlation(a, b) if statistics.pstdev(b) > 0 else None


def summarize(rows):
    out = []
    keys = sorted({(r["scenario"], r["arm"]) for r in rows})
    for scenario, arm in keys:
        runs = [r for r in rows if r["scenario"] == scenario and r["arm"] == arm]
        stats = []
        for run in runs:
            c = run["cycles"]
            od = [x["od_total"] for x in c]
            truth = [x["truth_total"] for x in c]
            entry = [x["entry"] for x in c]
            sample = [x["sample"] for x in c]
            stats.append(
                {
                    "ratio": statistics.fmean(od) / statistics.fmean(truth),
                    "od_cv": _cv(od),
                    "entry_cv": _cv(entry),
                    "sample_cv": _cv(sample),
                    "corr_entry": _corr(od, entry),
                    "od_over_entry": statistics.fmean(od) / statistics.fmean(entry),
                    "resid": statistics.fmean(x["resid"] for x in c),
                }
            )
        agg = {"scenario": scenario, "arm": arm, "runs": len(runs)}
        for key in stats[0]:
            values = [s[key] for s in stats if s[key] is not None]
            agg[key] = round(statistics.fmean(values), 3) if values else None
        out.append(agg)
    return out


def main() -> None:
    seeds = int(sys.argv[1])
    arms = sys.argv[2].split(",")
    scenarios = sys.argv[3].split(",")
    label = sys.argv[4]
    workers = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    jobs = [(s, a, k) for s in scenarios for a in arms for k in range(seeds)]
    with ProcessPoolExecutor(max_workers=workers, initializer=h._silence_solver) as pool:
        rows = list(pool.map(_task, jobs))
    OUT.mkdir(exist_ok=True)
    (OUT / f"{label}.json").write_text(json.dumps(rows))
    for agg in summarize(rows):
        print(json.dumps(agg), file=sys.stderr)


if __name__ == "__main__":
    main()
