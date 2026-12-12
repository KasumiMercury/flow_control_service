from __future__ import annotations

import json
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "od_stability"))

import _harness as h  # noqa: E402
import drain  # noqa: E402
from swap import drop_anchor  # noqa: E402


def _job(job: tuple[str, int, bool]) -> dict:
    name, seed, no_n3 = job
    with ExitStack() as stack:
        if no_n3:
            drop_anchor(stack, "node:n3")
        return drain._job((name, seed, "base"))


def main() -> None:
    label = sys.argv[1]
    no_n3 = len(sys.argv) > 2 and sys.argv[2] == "no_n3"
    jobs = [
        (name, seed, no_n3)
        for name in ("ring-transfer", "ring-transfer-clean")
        for seed in h.catalog.SCENARIOS[name].seeds
    ]
    with ProcessPoolExecutor(max_workers=8, initializer=h._silence_solver) as pool:
        rows = list(pool.map(_job, jobs))
    (HERE / "results" / f"{label}.json").write_text(json.dumps(rows, indent=1))
    for name in ("ring-transfer", "ring-transfer-clean"):
        mine = [r for r in rows if r["scenario"] == name]
        print(f"## {label} {name} (n={len(mine)})")
        print("| window | mixed origin est / truth | mixed origin error | OD L1 vs truth |")
        print("|---|---|---|---|")
        for w in drain.WINDOWS["ring-transfer"]:
            cells = [
                statistics.fmean(r["windows"][w][k] for r in mine)
                for k in ("mixed_origin", "mixed_origin_truth", "mixed_origin_error", "l1_all")
            ]
            print(f"| {w} | {cells[0]:.2f} / {cells[1]:.0f} | {cells[2]:.2f} | {cells[3]:.2f} |")
        rises = {n: [r["half_rise_min"][n] for r in mine] for n in mine[0]["half_rise_min"]}
        print("half rise:", rises)


if __name__ == "__main__":
    main()
