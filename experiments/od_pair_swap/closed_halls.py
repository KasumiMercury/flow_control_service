from __future__ import annotations

import json
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "od_stability"))

import _harness as h  # noqa: E402
import drain  # noqa: E402
import swap  # noqa: E402

from devtools import graph_builder  # noqa: E402
from devtools.timeline import catalog  # noqa: E402
from devtools.timeline.catalog import (  # noqa: E402
    DRAIN_ONSET,
    FILL_ONSET,
    TRANSFER_PEOPLE,
    TimelineScenario,
    _transfer,
)
from devtools.timeline.spec import Demand, RunSpec, split_devices  # noqa: E402
from flow_control.domain.enums import NodeKind  # noqa: E402
from flow_control.domain.graph import EdgeID  # noqa: E402

PRESET = "closed-halls"
NAME = "closed-halls-transfer"
HALLS = ("hallA", "hallB", "hallC")
EDGES = {
    "e_j1_hallA": ("j1", "hallA"),
    "e_j1_hallB": ("j1", "hallB"),
    "e_j1_hallC": ("j1", "hallC"),
    "e_j2_hallA": ("j2", "hallA"),
    "e_j2_hallB": ("j2", "hallB"),
    "e_j2_hallC": ("j2", "hallC"),
    "e_j1_j2": ("j1", "j2"),
}
WINDOWS = {
    "steady": (10.0, 30.0),
    "hallA drains": (30.0, 40.0),
    "tail 1": (40.0, 46.0),
    "hold": (46.0, 60.0),
    "hallC drains": (60.0, 70.0),
    "tail 2": (70.0, 76.0),
    "settle": (76.0, 90.0),
}


def closed_halls() -> graph_builder.BuiltGraph:
    b = graph_builder.GraphBuilder()
    b.node("j1", kind=NodeKind.TRANSIT_ONLY, boundary=False, pos=(0.0, 1.0))
    b.node("j2", kind=NodeKind.TRANSIT_ONLY, boundary=False, pos=(0.0, -1.0))
    for i, hall in enumerate(HALLS):
        b.node(hall, kind=NodeKind.GOAL_TRANSIT_MIXED, boundary=False, pos=(1.5, 1.5 - 1.5 * i))
    for edge_id, (a, z) in EDGES.items():
        b.edge(edge_id, a, z)
    return b.build()


def _spec(name: str, noise: str | None) -> RunSpec:
    out_demand, *out_standing = _transfer(
        "hallA", "hallC", ("e_j1_hallA", "e_j1_hallC"), FILL_ONSET
    )
    back_demand, *back_standing = _transfer(
        "hallC", "hallA", ("e_j2_hallC", "e_j2_hallA"), DRAIN_ONSET
    )
    anchors = (*(f"edge:{e}" for e in EDGES), *(f"node:{n}" for n in HALLS))
    return RunSpec(
        name=name,
        preset=PRESET,
        demands=(
            Demand("hallA", "hallB", 8.0, ("e_j1_hallA", "e_j1_hallB")),
            Demand("hallB", "hallC", 8.0, ("e_j2_hallB", "e_j2_hallC")),
            Demand("hallC", "hallA", 8.0, ("e_j2_hallC", "e_j1_j2", "e_j1_hallA")),
            out_demand,
            back_demand,
        ),
        devices=split_devices(anchors, 1),
        node_people={"hallA": 20.0 + TRANSFER_PEOPLE, "hallB": 20.0, "hallC": 20.0},
        standing=(*out_standing, *back_standing),
        duration_min=DRAIN_ONSET + 30.0,
        onset_min=FILL_ONSET,
        noise=noise,
        demand_probe=True,
    )


def register(stack: ExitStack) -> None:
    scenarios = {
        NAME: TimelineScenario(NAME, "P3", _spec(NAME, "p5"), catalog.SEEDS_STEADY),
        f"{NAME}-clean": TimelineScenario(
            f"{NAME}-clean", "P3", _spec(f"{NAME}-clean", None), (0,)
        ),
    }
    stack.enter_context(mock.patch.dict(graph_builder.PRESETS, {PRESET: closed_halls}))
    stack.enter_context(mock.patch.dict(catalog.SCENARIOS, scenarios))
    stack.enter_context(
        mock.patch.object(h, "PROBE_TRIGGER", h.PROBE_TRIGGER | {PRESET: (EdgeID("e_j1_hallA"),)})
    )
    stack.enter_context(mock.patch.dict(swap.WINDOW, {NAME: (10.0, 30.0)}))
    stack.enter_context(mock.patch.object(swap, "PROBED", {*swap.PROBED, NAME}))
    stack.enter_context(mock.patch.dict(drain.WINDOWS, {NAME: WINDOWS}))
    stack.enter_context(
        mock.patch.dict(drain.DRAINS, {NAME: (("hallA", FILL_ONSET), ("hallC", DRAIN_ONSET))})
    )


def _job(job: tuple[str, str, int, str]) -> dict:
    kind, scenario, seed, arm = job
    with ExitStack() as stack:
        register(stack)
        if arm == "no_hallC":
            swap.drop_anchor(stack, "node:hallC")
        row = (
            swap._task((scenario, seed, "base"))
            if kind == "swap"
            else drain._job((scenario, seed, "base"))
        )
    return row | {"arm": arm}


def _print_drain(rows: list[dict], label: str) -> None:
    for arm in sorted({r["arm"] for r in rows}):
        for name in (NAME, f"{NAME}-clean"):
            mine = [r for r in rows if r["scenario"] == name and r["arm"] == arm]
            print(f"## {label} {arm} {name} (n={len(mine)})")
            print("| window | mixed origin est / truth | mixed origin error | OD L1 vs truth |")
            print("|---|---|---|---|")
            for w in WINDOWS:
                cells = [
                    statistics.fmean(r["windows"][w][k] for r in mine)
                    for k in ("mixed_origin", "mixed_origin_truth", "mixed_origin_error", "l1_all")
                ]
                print(
                    f"| {w} | {cells[0]:.2f} / {cells[1]:.0f} | {cells[2]:.2f} | {cells[3]:.2f} |"
                )
            rises = {n: [r["half_rise_min"][n] for r in mine] for n in mine[0]["half_rise_min"]}
            print("half rise:", rises)


def main() -> None:
    kind, label = sys.argv[1], sys.argv[2]
    arms = sys.argv[3].split(",") if len(sys.argv) > 3 else ["base"]
    names = (NAME,) if kind == "swap" else (NAME, f"{NAME}-clean")
    seeds = {NAME: catalog.SEEDS_STEADY, f"{NAME}-clean": (0,)}
    jobs = [(kind, n, seed, arm) for n in names for arm in arms for seed in seeds[n]]
    with ProcessPoolExecutor(max_workers=8, initializer=h._silence_solver) as pool:
        rows = list(pool.map(_job, jobs))
    (HERE / "results" / f"{label}.json").write_text(json.dumps(rows, indent=1))
    if kind == "drain":
        _print_drain(rows, label)


if __name__ == "__main__":
    main()
