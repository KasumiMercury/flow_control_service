from __future__ import annotations

import json
import time

import _harness as h

STEADY = ("venue-steady-noise", "venue-steady-dwell", "school-steady-noise")
SURGE = (
    "venue-surge-ramp4",
    "venue-surge-step3",
    "venue-persist-k1-per-report",
    "venue-persist-k4-fixed30",
    "venue-persist-plateau",
)
ONE_SHOT = ("school-north-stair-peak", "school-south-stair-peak", "school-north-stair-maintenance")
CANDIDATES = (
    "base",
    "b2b",
    "mixed_net",
    "no_mixed_origin",
    "b2b+mixed_net",
    "b2b+no_mixed_origin",
    "b2b+mixed_net+imputed_forward",
)
RI_CANDIDATES = ("base", "b2b", "mixed_net", "b2b+mixed_net", "b2b+mixed_net+imputed_forward")
OD_ONLY = ("dead_end",)
STEADY_COLUMNS = (
    ("od_total", "OD 合計"),
    ("missing_in", "欠落 範囲内"),
    ("missing_b2b", "欠落 境界間"),
    ("spurious", "余分"),
    ("churn", "OD 変化率"),
    ("set_change", "組の入替"),
    ("cv_ratio", "旧 CV 比"),
    ("probe_ri_l1", "RI L1"),
    ("probe_vs_oracle_all", "全移動の真値 OD の RI との差"),
    ("probe_vs_oracle_in", "範囲内の真値 OD の RI との差"),
)
SURGE_COLUMNS = (
    ("fire_od_commodities", "発火時の OD の組"),
    ("fire_od_total", "発火時の OD 合計"),
    ("fire_truth_total", "発火時の真値合計"),
    ("fire_vs_oracle_all", "全移動の真値 OD の RI との差"),
    ("fire_vs_oracle_in", "範囲内の真値 OD の RI との差"),
    ("seed_spread", "seed 間の RI の差"),
    ("fire_ri_l1", "続く発火の RI L1"),
    ("fire_directions", "方向の提案"),
)
ONE_SHOT_SEEDS = 20
ONE_SHOT_COLUMNS = (
    ("truth_total", "真値合計"),
    ("clean_od_l1", "揺れなし OD 誤差"),
    ("clean_ri_vs_oracle", "揺れなし RI 差"),
    ("noise_od_l1", "揺れ OD 誤差"),
    ("noise_ri_vs_oracle", "揺れ RI 差"),
    ("gain_od_l1", "ゲイン OD 誤差"),
    ("gain_ri_vs_oracle", "ゲイン RI 差"),
    ("tiny_od_l1", "1% の揺れ OD 誤差"),
    ("tiny_ri_vs_oracle", "1% の揺れ RI 差"),
)


def _section(title: str, agg: list[dict], scenarios, columns) -> list[str]:
    lines = []
    for scenario in scenarios:
        lines += ["", f"## {title}: {scenario}", ""]
        rows = [
            [a["arm"], *(a.get(key) for key, _ in columns)]
            for a in agg
            if a["scenario"] == scenario
        ]
        lines.append(h.md_table(["arm", *(label for _, label in columns)], rows))
    return lines


def main() -> None:
    started = time.perf_counter()
    jobs = [
        (s, seed, arm, arm in RI_CANDIDATES)
        for s in STEADY
        for arm in CANDIDATES + OD_ONLY
        for seed in range(5)
    ]
    jobs += [
        (s, seed, arm, False)
        for s in SURGE
        for arm in CANDIDATES
        for seed in h.catalog.SCENARIOS[s].seeds
    ]
    rows = h.run_jobs(jobs)
    agg = h.aggregate(rows)
    one_shot = h.one_shot_table(ONE_SHOT, CANDIDATES, ONE_SHOT_SEEDS)
    mismatches = h.fire_time_mismatches(agg)
    h.RESULTS.mkdir(exist_ok=True)
    (h.RESULTS / "prototype.json").write_text(
        json.dumps({"runs": rows, "agg": agg, "one_shot": one_shot}, indent=1)
    )
    lines = [
        "# prototype",
        "",
        f"wall {time.perf_counter() - started:.0f} s. Definitions in ../od_stability_notes.md.",
        "Fire times per seed differ from base in: " + (", ".join(mismatches) or "none"),
        f"Steady RI columns only for {', '.join(RI_CANDIDATES)}, over minutes {h.PROPOSAL_WINDOW_MIN}.",
    ]
    lines += _section("steady", agg, STEADY, STEADY_COLUMNS)
    lines += _section("surge", agg, SURGE, SURGE_COLUMNS)
    lines += _section("one-shot", one_shot, ONE_SHOT, ONE_SHOT_COLUMNS)
    (h.RESULTS / "prototype.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
