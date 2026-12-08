# timeline run-all: baseline-develop

Measured on 2026-12-09T00:07:17+09:00. Wall time 179 s with 10 workers. Definitions in `devtools/timeline/README.md`.

| scenario | prop | runs | cycles/min | fires/run | false fires | pre-start fires | delay min (median [p10-p90]) | refire min / median | proposals/h | invariance mismatches | RI L1 (n) | demand CV ratio (n) [OD / flow per min] | explained |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| venue-steady-noise | P2 P3 | 5 | 2.0 | 0.0 | 0 | 0 | - | - | 0.00 | - | - (0) | 5.44 (5) [1.45 / 91.2] | 1.00 |
| venue-surge-ramp4 | latency | 10 | 2.0 | 1.0 | 0 | 0 | 14.2 [11.5-16.0] | - | 0.67 | - | - (0) | - | 0.49 |
| venue-surge-step3 | latency | 10 | 2.0 | 0.5 | 0 | 0 | 6.0 [5.5-6.5] miss 5/10 | - | 0.33 | - | - (0) | - | 0.70 |
| venue-surge-ramp4-hist15 | P4 | 10 | 2.0 | 0.4 | 0 | 0 | 16.2 [14.0-16.5] miss 6/10 | - | 0.27 | - | - (0) | - | 0.80 |
| venue-surge-ramp4-hist0 | P4 | 10 | 2.0 | 0.2 | 0 | 0 | 14.8 [13.0-13.0] miss 8/10 | - | 0.13 | - | - (0) | - | 0.90 |
| venue-persist-k1-per-report | P2 | 10 | 2.0 | 1.5 | 0 | 0 | 12.2 [10.5-14.0] | 60.0 / 60.0 | 0.64 | - | 3.34 (5) | - | 0.40 |
| venue-persist-k4-per-report | P1 | 10 | 8.0 | 1.6 | 0 | 0 | 12.4 [10.4-13.6] | 60.0 / 60.0 | 0.69 | 9 vs k1-per-report<br>1 vs k4-fixed30 | 3.08 (6) | - | 0.37 |
| venue-persist-k4-aligned-per-report | P1 | 10 | 8.0 | 1.5 | 0 | 0 | 12.8 [11.0-14.0] | 60.0 / 60.0 | 0.64 | 2 vs k1-per-report | 3.37 (5) | - | 0.41 |
| venue-persist-k1-fixed30 | P2 | 10 | 2.0 | 1.5 | 0 | 0 | 12.2 [10.5-14.0] | 60.0 / 60.0 | 0.64 | - | 3.34 (5) | - | 0.40 |
| venue-persist-k4-fixed30 | P1 | 10 | 2.0 | 1.7 | 0 | 0 | 12.5 [10.5-13.5] | 60.0 / 60.0 | 0.73 | 6 vs k1-fixed30 | 2.99 (7) | - | 0.33 |
| venue-persist-k1-per-report-clean | P1 | 1 | 2.0 | 1.0 | 0 | 0 | 13.0 [13.0-13.0] | - | 0.43 | - | - (0) | - | 0.57 |
| venue-persist-k4-per-report-clean | P1 | 1 | 8.0 | 1.0 | 0 | 0 | 13.1 [13.1-13.1] | - | 0.43 | 0 vs k1-per-report-clean<br>0 vs k4-fixed30-clean | - (0) | - | 0.57 |
| venue-persist-k4-aligned-per-report-clean | P1 | 1 | 8.0 | 1.0 | 0 | 0 | 13.0 [13.0-13.0] | - | 0.43 | 0 vs k1-per-report-clean | - (0) | - | 0.57 |
| venue-persist-k1-fixed30-clean | P1 | 1 | 2.0 | 1.0 | 0 | 0 | 13.0 [13.0-13.0] | - | 0.43 | - | - (0) | - | 0.57 |
| venue-persist-k4-fixed30-clean | P1 | 1 | 2.0 | 1.0 | 0 | 0 | 13.0 [13.0-13.0] | - | 0.43 | 0 vs k1-fixed30-clean | - (0) | - | 0.57 |
| venue-persist-plateau | P2 | 10 | 2.0 | 1.7 | 0 | 0 | 12.2 [10.5-14.0] | 60.0 / 60.0 | 0.73 | - | 2.81 (7) | - | 0.33 |
| school-steady-noise | P2 P3 | 5 | 2.0 | 0.0 | 0 | 0 | - | - | 0.00 | - | - (0) | 7.16 (5) [3.08 / 208.9] | 1.00 |

## Verdicts per scenario (all seeds), unexplained in brackets

- venue-steady-noise: SKIPPED_NO_TRIGGER 1205
- venue-surge-ramp4: OPTIMIZED 10 [10], QUEUED 12 [12], SKIPPED_COOLDOWN 909 [909], SKIPPED_NO_TRIGGER 879
- venue-surge-step3: OPTIMIZED 5 [5], QUEUED 2 [2], SKIPPED_COOLDOWN 532 [532], SKIPPED_NO_TRIGGER 1271
- venue-surge-ramp4-hist15: OPTIMIZED 4 [4], QUEUED 1 [1], SKIPPED_COOLDOWN 351 [351], SKIPPED_NO_TRIGGER 1454
- venue-surge-ramp4-hist0: OPTIMIZED 2 [2], QUEUED 1 [1], SKIPPED_COOLDOWN 180 [180], SKIPPED_NO_TRIGGER 1617
- venue-persist-k1-per-report: OPTIMIZED 15 [15], QUEUED 26 [26], SKIPPED_COOLDOWN 1633 [1633], SKIPPED_NO_TRIGGER 1136
- venue-persist-k4-per-report: OPTIMIZED 16 [16], QUEUED 29 [29], SKIPPED_COOLDOWN 7038 [7038], SKIPPED_NO_TRIGGER 4127
- venue-persist-k4-aligned-per-report: OPTIMIZED 15 [15], QUEUED 26 [26], SKIPPED_COOLDOWN 6640 [6640], SKIPPED_NO_TRIGGER 4559
- venue-persist-k1-fixed30: OPTIMIZED 15 [15], QUEUED 26 [26], SKIPPED_COOLDOWN 1633 [1633], SKIPPED_NO_TRIGGER 1136
- venue-persist-k4-fixed30: OPTIMIZED 17 [17], QUEUED 27 [27], SKIPPED_COOLDOWN 1829 [1829], SKIPPED_NO_TRIGGER 937
- venue-persist-k1-per-report-clean: OPTIMIZED 1 [1], QUEUED 2 [2], SKIPPED_COOLDOWN 117 [117], SKIPPED_NO_TRIGGER 161
- venue-persist-k4-per-report-clean: OPTIMIZED 1 [1], QUEUED 2 [2], SKIPPED_COOLDOWN 477 [477], SKIPPED_NO_TRIGGER 641
- venue-persist-k4-aligned-per-report-clean: OPTIMIZED 1 [1], QUEUED 5 [5], SKIPPED_COOLDOWN 474 [474], SKIPPED_NO_TRIGGER 644
- venue-persist-k1-fixed30-clean: OPTIMIZED 1 [1], QUEUED 2 [2], SKIPPED_COOLDOWN 117 [117], SKIPPED_NO_TRIGGER 161
- venue-persist-k4-fixed30-clean: OPTIMIZED 1 [1], QUEUED 2 [2], SKIPPED_COOLDOWN 117 [117], SKIPPED_NO_TRIGGER 161
- venue-persist-plateau: OPTIMIZED 17 [17], QUEUED 26 [26], SKIPPED_COOLDOWN 1834 [1834], SKIPPED_NO_TRIGGER 933
- school-steady-noise: SKIPPED_NO_TRIGGER 1205

## Fire times per seed (minutes from t=0)

- venue-steady-noise: s0: none; s1: none; s2: none; s3: none; s4: none
- venue-surge-ramp4: s0: 44.5; s1: 46.0; s2: 41.5; s3: 44.5; s4: 47.0; s5: 44.0; s6: 43.0; s7: 44.5; s8: 41.5; s9: 43.0
- venue-surge-step3: s0: none; s1: 35.5; s2: 36.0; s3: none; s4: none; s5: none; s6: none; s7: 39.0; s8: 36.0; s9: 36.5
- venue-surge-ramp4-hist15: s0: none; s1: 47.5; s2: none; s3: none; s4: 46.0; s5: none; s6: 46.5; s7: none; s8: 44.0; s9: none
- venue-surge-ramp4-hist0: s0: none; s1: none; s2: none; s3: none; s4: none; s5: none; s6: none; s7: 43.0; s8: none; s9: 46.5
- venue-persist-k1-per-report: s0: 34.0; s1: 31.5; s2: 31.5; s3: 34.0, 94.0; s4: 35.0, 95.0; s5: 32.0; s6: 32.5, 92.5; s7: 31.0, 91.0; s8: 30.5; s9: 33.0, 93.0
- venue-persist-k4-per-report (vs venue-persist-k1-per-report: [0, 0, 0, 0, 4, 1, 3, 0, 1, 0]) (vs venue-persist-k4-fixed30: [0, 0, 0, 0, 0, 0, 1, 0, 0, 0]): s0: 34.1; s1: 31.6; s2: 31.9; s3: 33.5, 93.5; s4: 33.6, 93.6; s5: 33.0, 93.0; s6: 31.4; s7: 30.4, 90.4; s8: 31.5, 91.5; s9: 33.4, 93.4
- venue-persist-k4-aligned-per-report (vs venue-persist-k1-per-report: [0, 0, 0, 0, 0, 1, 1, 0, 0, 0]): s0: 34.0; s1: 32.0; s2: 32.0; s3: 34.0, 94.0; s4: 35.0, 95.0; s5: 32.5, 92.5; s6: 33.0; s7: 31.5, 91.5; s8: 31.0; s9: 33.5, 93.5
- venue-persist-k1-fixed30: s0: 34.0; s1: 31.5; s2: 31.5; s3: 34.0, 94.0; s4: 35.0, 95.0; s5: 32.0; s6: 32.5, 92.5; s7: 31.0, 91.0; s8: 30.5; s9: 33.0, 93.0
- venue-persist-k4-fixed30 (vs venue-persist-k1-fixed30: [0, 0, 0, 0, 4, 1, 0, 0, 1, 0]): s0: 34.0; s1: 31.5; s2: 32.0; s3: 33.5, 93.5; s4: 33.5, 93.5; s5: 33.0, 93.0; s6: 31.5, 91.5; s7: 30.5, 90.5; s8: 31.5, 91.5; s9: 33.5, 93.5
- venue-persist-k1-per-report-clean: s0: 33.0
- venue-persist-k4-per-report-clean (vs venue-persist-k1-per-report-clean: [0]) (vs venue-persist-k4-fixed30-clean: [0]): s0: 33.1
- venue-persist-k4-aligned-per-report-clean (vs venue-persist-k1-per-report-clean: [0]): s0: 33.0
- venue-persist-k1-fixed30-clean: s0: 33.0
- venue-persist-k4-fixed30-clean (vs venue-persist-k1-fixed30-clean: [0]): s0: 33.0
- venue-persist-plateau: s0: 34.0; s1: 31.5, 91.5; s2: 31.5, 91.5; s3: 34.0, 94.0; s4: 35.0; s5: 32.0, 92.0; s6: 32.5, 92.5; s7: 31.0; s8: 30.5, 90.5; s9: 33.0, 93.0
- school-steady-noise: s0: none; s1: none; s2: none; s3: none; s4: none
