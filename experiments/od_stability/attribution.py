from __future__ import annotations

import json
import time

import _harness as h

SCENARIOS = ("school-steady-noise", "venue-steady-noise", "venue-steady-dwell")
SEEDS = range(5)
ARMS = (
    "base",
    "docc_exact",
    "docc_absent",
    "b2b",
    "b2b+docc_exact",
    "no_cut",
    "b2b+no_cut",
    "imputed_forward",
    "oracle_stay",
    "oracle_stay+b2b",
    "camera_off",
    "crowd_regular",
    "camera_off+crowd_regular",
    "dev4",
    "dev4+b2b",
    "oracle_stay+camera_off+crowd_regular",
)
RI_ARMS = ("base", "docc_exact", "b2b", "b2b+docc_exact")
COLUMNS = (
    ("od_total", "OD 合計"),
    ("truth_in", "真値 範囲内"),
    ("truth_b2b", "真値 境界間"),
    ("missing_in", "欠落 範囲内"),
    ("missing_b2b", "欠落 境界間"),
    ("spurious", "余分"),
    ("churn", "OD 変化率"),
    ("set_change", "組の入替"),
    ("cv_ratio", "旧 CV 比"),
    ("probe_ri_l1", "RI L1"),
    ("oracle_all_ri_l1", "全移動の真値 OD の RI L1"),
    ("probe_vs_oracle_all", "全移動の真値 OD の RI との差"),
    ("probe_vs_oracle_in", "範囲内の真値 OD の RI との差"),
)


def main() -> None:
    started = time.perf_counter()
    jobs = [(s, seed, arm, arm in RI_ARMS) for s in SCENARIOS for arm in ARMS for seed in SEEDS]
    rows = h.run_jobs(jobs)
    agg = h.aggregate(rows)
    h.RESULTS.mkdir(exist_ok=True)
    (h.RESULTS / "attribution.json").write_text(json.dumps({"runs": rows, "agg": agg}, indent=1))
    lines = [
        "# attribution",
        "",
        f"5 seeds per row, wall {time.perf_counter() - started:.0f} s. Definitions in ../od_stability_notes.md.",
        f"RI columns only for {', '.join(RI_ARMS)}, over minutes {h.PROPOSAL_WINDOW_MIN}.",
    ]
    for scenario in SCENARIOS:
        lines += ["", f"## {scenario}", ""]
        table = [
            [a["arm"], *(a[key] for key, _ in COLUMNS)] for a in agg if a["scenario"] == scenario
        ]
        lines.append(h.md_table(["arm", *(label for _, label in COLUMNS)], table))
    (h.RESULTS / "attribution.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
