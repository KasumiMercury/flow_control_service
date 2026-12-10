from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

RESULTS = Path(__file__).resolve().parent / "results"
OFF = {"base": "off", "win": "off", "odwin": "odwin+off", "odwin+win": "odwin+off"}
OFF |= {"dead_end": "dead_end+off", "dead_end+win": "dead_end+off", "win5": "off", "winols": "off"}
for _k in ("odwin5", "odwinols"):
    for _d in ("", "+win", "+win5", "+winols"):
        OFF[_k + _d] = _k + "+off"


def _mean(values):
    kept = [v for v in values if v is not None]
    return statistics.fmean(kept) if kept else None


def _lift(row, off):
    if off is None:
        return None
    pairs = list(
        zip(row["probe_ri"] or row["fire_ri"], off["probe_ri"] or off["fire_ri"], strict=False)
    )
    if not pairs:
        return None
    return statistics.fmean(
        max((a.get(k, 0.0) - b.get(k, 0.0) for k in a.keys() | b.keys()), default=0.0)
        for a, b in pairs
    )


def _fmt(value):
    return "-" if value is None else f"{value:.2f}"


def main() -> None:
    rows = [
        r for label in sys.argv[1:] for r in json.loads((RESULTS / f"{label}.json").read_text())
    ]
    index = {(r["scenario"], r["arm"], r["seed"]): r for r in rows}
    print(
        "| scenario | arm | OD/truth | OD CV | OD err | probe_ri_l1 | lift | fire_ri_l1 "
        "| oracle fire_ri_l1 | fire vs oracle | fire OD/truth | demand CV ratio | resid "
        "| fires = base |"
    )
    print("|---" * 14 + "|")
    for scenario in sorted({r["scenario"] for r in rows}):
        for arm in dict.fromkeys(r["arm"] for r in rows if r["scenario"] == scenario):
            if arm.endswith("off"):
                continue
            items = [r for r in rows if r["scenario"] == scenario and r["arm"] == arm]
            lifts = [_lift(r, index.get((scenario, OFF.get(arm), r["seed"]))) for r in items]
            same = all(
                r["fires"] == index[(scenario, "base", r["seed"])]["fires"]
                for r in items
                if (scenario, "base", r["seed"]) in index
            )
            fire_ratio = _mean(
                r["fire_od_total"] / r["fire_truth_total"]
                for r in items
                if r["fire_od_total"] is not None and r["fire_truth_total"]
            )
            print(
                f"| {scenario} | {arm} | "
                + " | ".join(
                    _fmt(v)
                    for v in (
                        _mean(r["od_ratio"] for r in items),
                        _mean(r["od_cv"] for r in items),
                        _mean(r["od_err"] for r in items),
                        _mean(r["probe_ri_l1"] for r in items),
                        _mean(lifts),
                        _mean(r["fire_ri_l1"] for r in items),
                        _mean(r.get("fire_oracle_ri_l1") for r in items),
                        _mean(r["fire_vs_oracle_all"] for r in items),
                        fire_ratio,
                        _mean(r["cv_ratio"] for r in items),
                        _mean(r.get("resid") for r in items),
                    )
                )
                + f" | {'yes' if same else 'NO'} |"
            )


if __name__ == "__main__":
    main()
