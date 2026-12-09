from __future__ import annotations

import json
import statistics
from concurrent.futures import ProcessPoolExecutor

import _harness as h

from flow_control.domain.enums import NodeKind

SCENARIOS = ("venue-fill-drain", "ring-transfer")
ARMS = ("base", "mixed_net", "mixed_min", "b2b", "b2b+mixed_net", "b2b+mixed_min")
RING_ARMS = ("base", "mixed_net", "mixed_min")
ONE_SHOT = ("school-north-stair-peak", "school-south-stair-peak", "school-north-stair-maintenance")
ONE_SHOT_SEEDS = 10
WINDOWS = {
    "venue-fill-drain": {
        "steady": (10.0, 30.0),
        "fill": (30.0, 40.0),
        "hold": (40.0, 60.0),
        "drain": (60.0, 70.0),
        "tail": (70.0, 76.0),
        "settle": (76.0, 90.0),
    },
    "ring-transfer": {
        "steady": (10.0, 30.0),
        "n0 drains": (30.0, 40.0),
        "tail 1": (40.0, 46.0),
        "hold": (46.0, 60.0),
        "n3 drains": (60.0, 70.0),
        "tail 2": (70.0, 76.0),
        "settle": (76.0, 90.0),
    },
}
DRAINS = {"venue-fill-drain": (("hallA", 60.0),), "ring-transfer": (("n0", 30.0), ("n3", 60.0))}


def _mixed(preset: str) -> set[str]:
    graph = h.graph_builder.get_preset(preset).graph
    return {n.node_id.value for n in graph.nodes if n.kind == NodeKind.GOAL_TRANSIT_MIXED}


def _origin_total(od: dict[str, float], nodes: set[str]) -> float:
    return sum(v for k, v in od.items() if k.split(">")[0] in nodes)


def _windows(run: h.Run, scenario: str, mixed: set[str]) -> dict[str, dict[str, float]]:
    out = {}
    for name, (lo, hi) in WINDOWS[scenario].items():
        cycles = [c for c in run.cycles if lo <= c.t_min < hi]
        out[name] = {
            "mixed_origin": statistics.fmean(_origin_total(c.od, mixed) for c in cycles),
            "mixed_origin_truth": statistics.fmean(_origin_total(c.truth, mixed) for c in cycles),
            "mixed_origin_error": statistics.fmean(
                sum(
                    abs(c.od.get(k, 0.0) - c.truth.get(k, 0.0))
                    for k in c.od.keys() | c.truth.keys()
                    if k.split(">")[0] in mixed
                )
                for c in cycles
            ),
            "l1_all": statistics.fmean(h.l1(c.od, c.truth) for c in cycles),
        }
    return out


def _half_rise(run: h.Run, node: str, onset: float) -> float | None:
    for c in run.cycles:
        if c.t_min >= onset and _origin_total(c.od, {node}) >= 3.0:
            return c.t_min - onset
    return None


def _job(job: tuple[str, int, str]) -> dict:
    scenario, seed, arm = job
    spec = h.catalog.SCENARIOS[scenario].spec
    base = scenario.removesuffix("-clean")
    run = h.simulate(scenario, seed, arm, proposals=False)
    return {
        "scenario": scenario,
        "seed": seed,
        "arm": arm,
        "windows": _windows(run, base, _mixed(spec.preset)),
        "half_rise_min": {node: _half_rise(run, node, onset) for node, onset in DRAINS[base]},
        "trace": [
            {"t": c.t_min, "od": h._round(c.od), "truth": h._round(c.truth)}
            for c in run.cycles
            if 25.0 <= c.t_min < 90.0
        ],
    }


def _jobs() -> list[tuple[str, int, str]]:
    jobs = []
    for scenario in SCENARIOS:
        arms = ARMS if scenario.startswith("venue") else RING_ARMS
        for name in (scenario, f"{scenario}-clean"):
            seeds = h.catalog.SCENARIOS[name].seeds
            jobs += [(name, seed, arm) for arm in arms for seed in seeds]
    return jobs


def _table(rows: list[dict], scenario: str) -> list[str]:
    arms = sorted({r["arm"] for r in rows if r["scenario"] == scenario}, key=ARMS.index)
    windows = list(WINDOWS[scenario.removesuffix("-clean")])
    lines = ["", f"## {scenario}", ""]
    header = ["arm", *windows, "half rise (min)"]
    body = []
    for arm in arms:
        mine = [r for r in rows if (r["scenario"], r["arm"]) == (scenario, arm)]
        cells = []
        for w in windows:
            est = statistics.fmean(r["windows"][w]["mixed_origin"] for r in mine)
            truth = statistics.fmean(r["windows"][w]["mixed_origin_truth"] for r in mine)
            err = statistics.fmean(r["windows"][w]["mixed_origin_error"] for r in mine)
            l1_all = statistics.fmean(r["windows"][w]["l1_all"] for r in mine)
            cells.append(f"{est:.2f}/{truth:.0f} e{err:.2f} L{l1_all:.1f}")
        rises = {
            node: [r["half_rise_min"][node] for r in mine] for node in mine[0]["half_rise_min"]
        }
        cells.append(
            " ".join(
                f"{node}:{statistics.fmean(v):.1f}"
                if all(x is not None for x in v)
                else f"{node}:miss{sum(x is None for x in v)}"
                for node, v in rises.items()
            )
        )
        body.append([arm, *cells])
    lines.append(h.md_table(header, body))
    return lines


def main() -> None:
    with ProcessPoolExecutor(max_workers=8, initializer=h._silence_solver) as pool:
        rows = list(pool.map(_job, _jobs()))
    one_shot = h.one_shot_table(ONE_SHOT, RING_ARMS, ONE_SHOT_SEEDS)
    h.RESULTS.mkdir(exist_ok=True)
    (h.RESULTS / "drain.json").write_text(
        json.dumps({"runs": rows, "one_shot": one_shot}, indent=1)
    )
    lines = [
        "# drain",
        "",
        "Cells: mixed-origin OD estimate/truth, e = mixed-origin pair L1 error,",
        "L = L1 error of all pairs vs all-movement truth (incl. ext->ext). Per-window means.",
        "half rise = minutes from drain onset until the drained node's origin OD first reaches 3 (half of 6).",
    ]
    for scenario in SCENARIOS:
        lines += _table(rows, scenario) + _table(rows, f"{scenario}-clean")
    lines += [
        "",
        f"## one-shot (OD L1 error / RI diff to true-OD proposal, {ONE_SHOT_SEEDS} seeds)",
        "",
    ]
    lines.append(
        h.md_table(
            ["scenario", "arm", *(p for p in ("clean", *h.ONE_SHOT_DRAWN))],
            [
                [
                    r["scenario"],
                    r["arm"],
                    *(
                        f"{h.fmt(r[f'{p}_od_l1'])} / {h.fmt(r[f'{p}_ri_vs_oracle'])}"
                        for p in ("clean", *h.ONE_SHOT_DRAWN)
                    ),
                ]
                for r in one_shot
            ],
        )
    )
    (h.RESULTS / "drain.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
