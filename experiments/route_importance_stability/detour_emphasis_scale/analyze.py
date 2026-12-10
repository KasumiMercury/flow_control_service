from __future__ import annotations

import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _fmt(x):
    return "-" if x is None else f"{x:.2f}"


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return statistics.fmean(xs) if xs else None


def _lift(on, off):
    if on is None or off is None:
        return None
    return max((on.get(k, 0.0) - off.get(k, 0.0) for k in on.keys() | off.keys()), default=0.0)


def main() -> None:
    rows = [r for f in sys.argv[1:] for r in json.loads((HERE / f"{f}.json").read_text())]
    by = defaultdict(dict)
    for r in rows:
        by[(r["scenario"], r["arm"])][r["seed"]] = r
    scenarios = sorted({s for s, _ in by})
    arms = list(dict.fromkeys(r["arm"] for r in rows))
    print(
        "| scenario | arm | probe_ri_l1 (per seed) | oracle_ri_l1 | fire_ri_l1 (per seed) | lift | fires same as base |"
    )
    print("|---|---|---|---|---|---|---|")
    for s in scenarios:
        base = by.get((s, "base"), {})
        off = by.get((s, "off"), {})
        for a in arms:
            group = by.get((s, a))
            if not group:
                continue
            seeds = sorted(group)
            probe = [group[k]["probe_ri_l1"] for k in seeds]
            fire = [group[k]["fire_ri_l1"] for k in seeds]
            same = all(group[k]["fire_times"] == base[k]["fire_times"] for k in seeds if k in base)
            if s.endswith("steady-noise"):
                lifts = [
                    _lift(x, y)
                    for k in seeds
                    if k in off
                    for x, y in zip(group[k]["probe_ri"], off[k]["probe_ri"], strict=True)
                ]
            else:
                lifts = [
                    _lift(x, y)
                    for k in seeds
                    if k in off and group[k]["fire_t"] == off[k]["fire_t"]
                    for x, y in zip(group[k]["fire_ri"], off[k]["fire_ri"], strict=True)
                ]
            print(
                f"| {s} | {a} | {_fmt(_mean(probe))} ({' '.join(_fmt(x) for x in probe)}) "
                f"| {_fmt(_mean(group[k]['oracle_ri_l1'] for k in seeds))} "
                f"| {_fmt(_mean(fire))} ({' '.join(_fmt(x) for x in fire)}) "
                f"| {_fmt(_mean(lifts))} | {same} |"
            )


if __name__ == "__main__":
    main()
