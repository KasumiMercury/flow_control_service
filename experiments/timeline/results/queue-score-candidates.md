# Queue score candidates

Measured on 2026-12-09 with a temporary switch in Detection (`QS_MODE`), removed before the commit that implements B3.
Each family runs 10 seeds. Definitions of the columns are in `devtools/timeline/README.md`; the families are `venue-growth-<cadence>`, `venue-worsen-<cadence>` and `venue-mild-<cadence>`, which disable the diversity rule (`queue_diversity_threshold` 99).

## Candidates

- B0, before this change: every hold adds max(s/p90, slope/θ) to the queue entry of its edge, and the cooldown breaks when the sum exceeds `queue_score_threshold` (80, the Observation default).
- B1: every hold adds score × minutes since the last credit of its edge (the watch start, the previous hold or the cooldown start, whichever is latest). The stagnation watch keeps running across queued holds and restarts only on a real fire. Threshold 440 score·min, which is 80 × 5.5, B0's hold spacing with one device every 30 s.
- B2: (score − 1) × minutes with the same crediting. Threshold = the cooldown length in minutes (60). Measured on `k1-per-report` and `k4-aligned-per-report` only.
- B3: no score. Inside the cooldown only the diversity rule fires; otherwise the queue fires once at the end of the cooldown, subject to the freshness guard.

## Hold spacing inside the cooldown

The stagnation watch restarts whenever the combined trigger holds, including when the hold is only queued.
A persisting condition therefore holds once every M + δ, where M is `high_stagnation_duration_min` (5) and δ is the gap to the first cycle after the restart, not once per cycle.
Measured spacing per edge: 5.5 min with one device every 30 s, 5.0 min with four aligned devices, 5.125 min with four devices offset by 7.5 s, 5.25 min with a cycle every 15 s.
Per-hold scores were 2 to 15 because the p90 is computed over a history that contains the current episode.

Peak B0 queue score over the whole catalog, excluding the growth family: 46.1 (`venue-worsen-k4-per-report`).
B0 never crossed 80 outside the growth family, so B3 is identical to B0 everywhere else. The fire times of all 28 other scenarios in the full `queue-score` run equal those of the B0 run, and its growth fire times equal those of the switched B3 run.

## Results

B3 rows come from the full `queue-score` run. Breaks count refires less than 60 min after the previous fire, over all seeds.

### venue-growth

| candidate | cadence | fires/run | breaks (all seeds) | 1st refire after proposal, min | min refire gap | worsening -> next fire, min | mismatches vs k1 |
|---|---|---|---|---|---|---|---|
| B0 | k1-per-report | 6.0 | 50 | 35.5 [30.0-38.5] | 11.5 | - | - |
| B0 | k4-per-report | 6.3 | 53 | 34.0 [26.9-36.0] | 10.4 | - | 93 |
| B0 | k4-aligned-per-report | 6.8 | 58 | 34.5 [30.5-39.5] | 10.5 | - | 90 |
| B0 | k4-fixed30 | 6.0 | 50 | 35.5 [27.5-38.0] | 11.5 | - | 34 |
| B0 | k4-fixed15 | 6.2 | 52 | 34.5 [27.0-36.8] | 10.8 | - | 90 |
| B1 | k1-per-report | 6.8 | 58 | 30.5 [27.5-36.0] | 11.5 | - | - |
| B1 | k4-per-report | 7.0 | 60 | 30.7 [24.6-32.5] | 11.8 | - | 70 |
| B1 | k4-aligned-per-report | 6.6 | 56 | 32.5 [29.5-34.5] | 12.0 | - | 76 |
| B1 | k4-fixed30 | 6.9 | 59 | 30.8 [24.5-32.5] | 11.5 | - | 63 |
| B1 | k4-fixed15 | 7.0 | 60 | 30.5 [24.5-32.5] | 11.8 | - | 66 |
| B2 | k1-per-report | 19.7 | 187 | 9.0 [8.0-12.0] | 5.0 | - | - |
| B2 | k4-aligned-per-report | 19.4 | 184 | 10.8 [9.5-13.5] | 5.0 | - | 157 |
| B3 | k1-per-report | 2.4 | 0 | 60.0 [60.0-60.0] | 60.0 | - | - |
| B3 | k4-per-report | 2.4 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 16 |
| B3 | k4-aligned-per-report | 2.4 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 6 |
| B3 | k4-fixed30 | 2.5 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 17 |
| B3 | k4-fixed15 | 2.4 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 16 |

### venue-worsen

| candidate | cadence | fires/run | breaks (all seeds) | 1st refire after proposal, min | min refire gap | worsening -> next fire, min | mismatches vs k1 |
|---|---|---|---|---|---|---|---|
| B0 | k1-per-report | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.2 [38.5-43.0] | - |
| B0 | k4-per-report | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.4 [38.4-42.1] | 8 |
| B0 | k4-aligned-per-report | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.8 [39.0-43.0] | 0 |
| B0 | k4-fixed30 | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.5 [38.5-42.0] | 4 |
| B0 | k4-fixed15 | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.5 [38.5-42.2] | 4 |
| B1 | k1-per-report | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.2 [38.5-43.0] | - |
| B1 | k4-per-report | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.4 [38.4-42.1] | 8 |
| B1 | k4-aligned-per-report | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.8 [39.0-43.0] | 0 |
| B1 | k4-fixed30 | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.5 [38.5-42.0] | 4 |
| B1 | k4-fixed15 | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.5 [38.5-42.2] | 4 |
| B2 | k1-per-report | 3.3 | 19 | 11.0 [8.5-31.0] | 7.5 | 10.0 [7.0-12.0] | - |
| B2 | k4-aligned-per-report | 3.5 | 18 | 19.2 [9.5-30.5] | 7.0 | 10.0 [7.0-12.0] | 14 |
| B3 | k1-per-report | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.2 [38.5-43.0] | - |
| B3 | k4-per-report | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.4 [38.4-42.1] | 8 |
| B3 | k4-aligned-per-report | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.8 [39.0-43.0] | 0 |
| B3 | k4-fixed30 | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.5 [38.5-42.0] | 4 |
| B3 | k4-fixed15 | 2.0 | 0 | 60.0 [60.0-60.0] | 60.0 | 40.5 [38.5-42.2] | 4 |

### venue-mild

| candidate | cadence | fires/run | breaks (all seeds) | 1st refire after proposal, min | min refire gap | worsening -> next fire, min | mismatches vs k1 |
|---|---|---|---|---|---|---|---|
| B0 | k1-per-report | 1.6 | 0 | 60.0 [60.0-60.0] | 60.0 | - | - |
| B0 | k4-per-report | 1.5 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 11 |
| B0 | k4-aligned-per-report | 1.8 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 6 |
| B0 | k4-fixed30 | 1.5 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 11 |
| B0 | k4-fixed15 | 1.5 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 11 |
| B1 | k1-per-report | 1.6 | 0 | 60.0 [60.0-60.0] | 60.0 | - | - |
| B1 | k4-per-report | 1.5 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 11 |
| B1 | k4-aligned-per-report | 1.8 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 6 |
| B1 | k4-fixed30 | 1.5 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 11 |
| B1 | k4-fixed15 | 1.5 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 11 |
| B2 | k1-per-report | 2.4 | 10 | 9.0 [8.0-12.0] | 8.0 | - | - |
| B2 | k4-aligned-per-report | 2.3 | 9 | 11.0 [9.5-60.0] | 9.5 | - | 21 |
| B3 | k1-per-report | 1.6 | 0 | 60.0 [60.0-60.0] | 60.0 | - | - |
| B3 | k4-per-report | 1.5 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 11 |
| B3 | k4-aligned-per-report | 1.8 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 6 |
| B3 | k4-fixed30 | 1.5 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 11 |
| B3 | k4-fixed15 | 1.5 | 0 | 60.0 [60.0-60.0] | 60.0 | - | 11 |

### First refire offset

Among seeds whose first proposal agreed with `k1-per-report` within 1 min, the time from the proposal to the first refire minus `k1-per-report`'s.
Subtracting the interval, not the refire time, keeps the offset of the first proposal out of the number.

| candidate | cadence | seeds with first proposal within 1 min of k1 | (refire - proposal) minus k1's, min (median [min-max]) |
|---|---|---|---|
| B0 | k4-per-report | 7 | -1.12 [-3.12 to +2.25] |
| B0 | k4-aligned-per-report | 9 | -1.00 [-2.50 to +1.00] |
| B0 | k4-fixed30 | 7 | +0.00 [-2.00 to +0.50] |
| B0 | k4-fixed15 | 7 | -1.00 [-2.75 to +2.75] |
| B1 | k4-per-report | 7 | +1.25 [-5.12 to +2.25] |
| B1 | k4-aligned-per-report | 9 | +1.50 [-1.50 to +2.50] |
| B1 | k4-fixed30 | 7 | +0.50 [-5.00 to +2.50] |
| B1 | k4-fixed15 | 7 | +1.00 [-5.25 to +2.25] |
| B2 | k4-aligned-per-report | 9 | +1.50 [+1.00 to +2.50] |
| B3 | k4-per-report | 7 | +0.00 [+0.00 to +0.00] |
| B3 | k4-aligned-per-report | 9 | +0.00 [+0.00 to +0.00] |
| B3 | k4-fixed30 | 7 | +0.00 [+0.00 to +0.00] |
| B3 | k4-fixed15 | 7 | +0.00 [+0.00 to +0.00] |

### Persist and diversity rows

| candidate | scenario | fires/run | proposals/h | refire min / median | invariance mismatches |
|---|---|---|---|---|---|
| B0 | venue-persist-k1-per-report | 1.5 | 0.64 | 60.00 / 60.00 | - |
| B0 | venue-persist-k4-per-report | 1.6 | 0.69 | 60.00 / 60.00 | 9 |
| B0 | venue-persist-plateau | 1.7 | 0.73 | 60.00 / 60.00 | - |
| B0 | venue-growth-with-diversity | 16.4 | 6.15 | 5.50 / 5.50 | - |
| B0 | venue-worsen-with-diversity | 2.1 | 0.90 | 32.50 / 60.00 | - |
| B1 | venue-persist-k1-per-report | 1.5 | 0.64 | 60.00 / 60.00 | - |
| B1 | venue-persist-k4-per-report | 1.6 | 0.69 | 60.00 / 60.00 | 9 |
| B1 | venue-persist-plateau | 1.7 | 0.73 | 60.00 / 60.00 | - |
| B1 | venue-growth-with-diversity | 18.1 | 6.79 | 5.00 / 5.00 | - |
| B1 | venue-worsen-with-diversity | 2.0 | 0.86 | 32.50 / 60.00 | - |
| B3 | venue-persist-k1-per-report | 1.5 | 0.64 | 60.00 / 60.00 | - |
| B3 | venue-persist-k4-per-report | 1.6 | 0.69 | 60.00 / 60.00 | 9 |
| B3 | venue-persist-plateau | 1.7 | 0.73 | 60.00 / 60.00 | - |
| B3 | venue-growth-with-diversity | 16.4 | 6.15 | 5.50 / 5.50 | - |
| B3 | venue-worsen-with-diversity | 2.1 | 0.90 | 32.50 / 60.00 | - |

## Choice

B3, decided by P7 between B1 and B3. P2 rules out B2, and B1's P1 result as implemented also favours B3.

- P1. Among seeds whose first proposal agreed with `k1-per-report` within 1 min, the time from the proposal to the first refire moved with the cadence by −3.12 to +2.75 min under B0 and −5.25 to +2.50 min under B1 (table "First refire offset").
  Under B3 it did not move: with the diversity rule off, the refire is always the first cycle after the cooldown end.
  B1 integrates score over time, so the cycle spacing cancels, but the integrand does not: with four aligned devices in per-report mode, Observation runs four cycles at the same timestamp, one after each report.
  In the measured switch only the first of them receives elapsed time, and its snapshot holds one fresh report out of four.
  Ten minutes after the proposal the aligned queue score was 0.85× the single-device one (median over the 9 seeds whose first proposal matched), and the interval to the first refire was 1.5 min longer (median).
  Staggered devices and fixed30 kept the ratio near 1 (0.97 and 1.01) yet spread as widely, down to −5.12 and −5.00 min.
  A different crediting rule for same-timestamp cycles was not tried.
  `k4-fixed30` is the cadence ADR-0142 (Proposed, at most one cycle per 30 s per event) would give; B0 and B1 still drifted there (−2.00 to +0.50 and −5.00 to +2.50 min).
- P2. B2 broke the cooldown in 10 of 10 `venue-mild-k1-per-report` runs and refired before the worsening in 6 of 10 `venue-worsen-k1-per-report` runs. B0, B1 and B3 never broke the cooldown in mild, worsen or the persist rows.
- P7. B3 removes `queue_score_threshold`. B1 would keep it with a new unit (score·min) and needs a new proto field so an old Observation's 80 is not read as 80 score·min, plus a verdict-dependent watch reset in two Detection modules.
- §4.3 intent. Only B2 refired soon after the 3× step (10 min), and it also refired without any worsening. B0, B1 and B3 fired at the cooldown end, about 40 min after the step. No score candidate captures "clear worsening".
- Loss. Score-only growth on at most three routes refires at the cooldown end (60 min after the proposal) instead of about 35 min (B0) or 30 min (B1). With the diversity rule at its default, growth on the four hot-path edges refires through diversity, and B0 and B3 are identical there (16.4 fires/run, refire every 5.5 min).

The diversity rule that remains has the same P1 problem when it refires repeatedly.
With the default `queue_diversity_threshold`, `venue-growth` refired every 5.5 min with one device and every 5.0 min with four aligned devices, so the fire times drifted apart: 17 against 18 to 19 fires in 140 min, 74 mismatches over 5 seeds (4 aligned devices) and 90 (4 staggered devices).
That is also a P2 problem (a proposal every 5.5 min), and it predates this change. Measured with the B3 code on a one-off variant of `venue-growth-with-diversity` per cadence, 5 seeds.

## Full catalog with B3

`queue-score.md` is the summary of `uv run python -m devtools timeline run-all --label queue-score`.

`uv run python -m devtools timeline compare baseline-develop queue-score`. The baseline predates the growth, worsen and mild families.

```text
venue-steady-noise: no change
venue-surge-ramp4: no change
venue-surge-step3: no change
venue-surge-ramp4-hist15: no change
venue-surge-ramp4-hist0: no change
venue-persist-k1-per-report: no change
venue-persist-k4-per-report: no change
venue-persist-k4-aligned-per-report: no change
venue-persist-k1-fixed30: no change
venue-persist-k4-fixed30: no change
venue-persist-k1-per-report-clean: no change
venue-persist-k4-per-report-clean: no change
venue-persist-k4-aligned-per-report-clean: no change
venue-persist-k1-fixed30-clean: no change
venue-persist-k4-fixed30-clean: no change
venue-persist-plateau: no change
school-steady-noise: no change
venue-growth-k1-per-report: only in against
venue-growth-k4-per-report: only in against
venue-growth-k4-aligned-per-report: only in against
venue-growth-k4-fixed30: only in against
venue-growth-k4-fixed15: only in against
venue-worsen-k1-per-report: only in against
venue-worsen-k4-per-report: only in against
venue-worsen-k4-aligned-per-report: only in against
venue-worsen-k4-fixed30: only in against
venue-worsen-k4-fixed15: only in against
venue-mild-k1-per-report: only in against
venue-mild-k4-per-report: only in against
venue-mild-k4-aligned-per-report: only in against
venue-mild-k4-fixed30: only in against
venue-mild-k4-fixed15: only in against
venue-growth-with-diversity: only in against
venue-worsen-with-diversity: only in against
```

Against the B0 run of the same catalog (`compare qs-b0 queue-score`, where `qs-b0` is the switched B0 run copied into the history):

```text
venue-steady-noise: no change
venue-surge-ramp4: no change
venue-surge-step3: no change
venue-surge-ramp4-hist15: no change
venue-surge-ramp4-hist0: no change
venue-persist-k1-per-report: no change
venue-persist-k4-per-report: no change
venue-persist-k4-aligned-per-report: no change
venue-persist-k1-fixed30: no change
venue-persist-k4-fixed30: no change
venue-persist-k1-per-report-clean: no change
venue-persist-k4-per-report-clean: no change
venue-persist-k4-aligned-per-report-clean: no change
venue-persist-k1-fixed30-clean: no change
venue-persist-k4-fixed30-clean: no change
venue-persist-plateau: no change
venue-growth-k1-per-report: fires_per_run 6.00 -> 2.40 (-3.60); refire_min_min 11.50 -> 60.00 (+48.50); refire_median_min 16.25 -> 60.00 (+43.75); proposals_per_hour 2.25 -> 0.90 (-1.35); route_importance_l1 2.60 -> 3.46 (+0.86)
venue-growth-k4-per-report: fires_per_run 6.30 -> 2.40 (-3.90); refire_min_min 10.38 -> 60.00 (+49.62); refire_median_min 15.38 -> 60.00 (+44.62); proposals_per_hour 2.36 -> 0.90 (-1.46); invariance_mismatches 93 -> 16 (-77.00); route_importance_l1 2.65 -> 3.73 (+1.09)
venue-growth-k4-aligned-per-report: fires_per_run 6.80 -> 2.40 (-4.40); refire_min_min 10.50 -> 60.00 (+49.50); refire_median_min 14.75 -> 60.00 (+45.25); proposals_per_hour 2.55 -> 0.90 (-1.65); invariance_mismatches 90 -> 6 (-84.00); route_importance_l1 2.71 -> 3.76 (+1.05)
venue-growth-k4-fixed30: fires_per_run 6.00 -> 2.50 (-3.50); refire_min_min 11.50 -> 60.00 (+48.50); refire_median_min 16.00 -> 60.00 (+44.00); proposals_per_hour 2.25 -> 0.94 (-1.31); invariance_mismatches 34 -> 17 (-17.00); route_importance_l1 2.80 -> 3.51 (+0.71)
venue-growth-k4-fixed15: fires_per_run 6.20 -> 2.40 (-3.80); refire_min_min 10.75 -> 60.00 (+49.25); refire_median_min 15.75 -> 60.00 (+44.25); proposals_per_hour 2.33 -> 0.90 (-1.43); invariance_mismatches 90 -> 16 (-74.00); route_importance_l1 2.39 -> 3.65 (+1.26)
venue-worsen-k1-per-report: no change
venue-worsen-k4-per-report: no change
venue-worsen-k4-aligned-per-report: no change
venue-worsen-k4-fixed30: no change
venue-worsen-k4-fixed15: no change
venue-mild-k1-per-report: no change
venue-mild-k4-per-report: no change
venue-mild-k4-aligned-per-report: no change
venue-mild-k4-fixed30: no change
venue-mild-k4-fixed15: no change
venue-growth-with-diversity: no change
venue-worsen-with-diversity: no change
school-steady-noise: no change
```
