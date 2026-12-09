# timeline run-all: queue-score

Measured on 2026-12-09T11:03:58+09:00. Wall time 1272 s with 10 workers. Definitions in `devtools/timeline/README.md`.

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
| venue-growth-k1-per-report | P1 | 10 | 2.0 | 2.4 | 0 | 0 | 20.5 [16.0-23.5] | 60.0 / 60.0 | 0.90 | - | 3.46 (14) | - | 0.25 |
| venue-growth-k4-per-report | P1 | 10 | 8.0 | 2.4 | 0 | 0 | 20.6 [18.1-23.0] | 60.0 / 60.0 | 0.90 | 16 vs venue-growth-k1-per-report | 3.73 (14) | - | 0.26 |
| venue-growth-k4-aligned-per-report | P1 | 10 | 8.0 | 2.4 | 0 | 0 | 20.8 [16.5-24.0] | 60.0 / 60.0 | 0.90 | 6 vs venue-growth-k1-per-report | 3.76 (14) | - | 0.25 |
| venue-growth-k4-fixed30 | P1 | 10 | 2.0 | 2.5 | 0 | 0 | 20.5 [18.0-23.0] | 60.0 / 60.0 | 0.94 | 17 vs venue-growth-k1-per-report | 3.51 (15) | - | 0.26 |
| venue-growth-k4-fixed15 | P1 | 10 | 4.0 | 2.4 | 0 | 0 | 20.6 [18.2-23.0] | 60.0 / 60.0 | 0.90 | 16 vs venue-growth-k1-per-report | 3.65 (14) | - | 0.26 |
| venue-worsen-k1-per-report | refire | 10 | 2.0 | 2.0 | 0 | 0 | 12.2 [10.5-14.0] | 60.0 / 60.0 | 0.86 | - | 4.05 (10) | - | 0.23 |
| venue-worsen-k4-per-report | refire | 10 | 8.0 | 2.0 | 0 | 0 | 12.4 [10.4-13.6] | 60.0 / 60.0 | 0.86 | 8 vs venue-worsen-k1-per-report | 3.69 (10) | - | 0.23 |
| venue-worsen-k4-aligned-per-report | refire | 10 | 8.0 | 2.0 | 0 | 0 | 12.8 [11.0-14.0] | 60.0 / 60.0 | 0.86 | 0 vs venue-worsen-k1-per-report | 3.73 (10) | - | 0.23 |
| venue-worsen-k4-fixed30 | refire | 10 | 2.0 | 2.0 | 0 | 0 | 12.5 [10.5-13.5] | 60.0 / 60.0 | 0.86 | 4 vs venue-worsen-k1-per-report | 3.60 (10) | - | 0.23 |
| venue-worsen-k4-fixed15 | refire | 10 | 4.0 | 2.0 | 0 | 0 | 12.5 [10.5-13.8] | 60.0 / 60.0 | 0.86 | 4 vs venue-worsen-k1-per-report | 3.68 (10) | - | 0.23 |
| venue-mild-k1-per-report | P2 | 10 | 2.0 | 1.6 | 0 | 0 | 20.5 [16.0-23.5] | 60.0 / 60.0 | 0.69 | - | 3.92 (6) | - | 0.41 |
| venue-mild-k4-per-report | P2 | 10 | 8.0 | 1.5 | 0 | 0 | 20.6 [18.1-23.0] | 60.0 / 60.0 | 0.64 | 11 vs venue-mild-k1-per-report | 3.78 (5) | - | 0.43 |
| venue-mild-k4-aligned-per-report | P2 | 10 | 8.0 | 1.8 | 0 | 0 | 20.8 [16.5-24.0] | 60.0 / 60.0 | 0.77 | 6 vs venue-mild-k1-per-report | 3.41 (8) | - | 0.35 |
| venue-mild-k4-fixed30 | P2 | 10 | 2.0 | 1.5 | 0 | 0 | 20.5 [18.0-23.0] | 60.0 / 60.0 | 0.64 | 11 vs venue-mild-k1-per-report | 3.55 (5) | - | 0.43 |
| venue-mild-k4-fixed15 | P2 | 10 | 4.0 | 1.5 | 0 | 0 | 20.6 [18.2-23.0] | 60.0 / 60.0 | 0.64 | 11 vs venue-mild-k1-per-report | 3.59 (5) | - | 0.43 |
| venue-growth-with-diversity | P2 | 10 | 2.0 | 16.4 | 0 | 0 | 20.5 [16.0-23.5] | 5.5 / 5.5 | 6.15 | - | 2.24 (154) | - | 0.25 |
| venue-worsen-with-diversity | P2 | 10 | 2.0 | 2.1 | 0 | 0 | 12.2 [10.5-14.0] | 32.5 / 60.0 | 0.90 | - | 3.96 (11) | - | 0.23 |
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
- venue-growth-k1-per-report: OPTIMIZED 24 [24], QUEUED 607 [607], SKIPPED_COOLDOWN 1767 [1767], SKIPPED_NO_TRIGGER 812
- venue-growth-k4-per-report: OPTIMIZED 24 [24], QUEUED 683 [683], SKIPPED_COOLDOWN 8812 [8812], SKIPPED_NO_TRIGGER 3291
- venue-growth-k4-aligned-per-report: OPTIMIZED 24 [24], QUEUED 631 [631], SKIPPED_COOLDOWN 8938 [8938], SKIPPED_NO_TRIGGER 3247
- venue-growth-k4-fixed30: OPTIMIZED 25 [25], QUEUED 622 [622], SKIPPED_COOLDOWN 1741 [1741], SKIPPED_NO_TRIGGER 822
- venue-growth-k4-fixed15: OPTIMIZED 24 [24], QUEUED 639 [639], SKIPPED_COOLDOWN 4100 [4100], SKIPPED_NO_TRIGGER 1647
- venue-worsen-k1-per-report: OPTIMIZED 20 [20], QUEUED 62 [62], SKIPPED_COOLDOWN 2078 [2078], SKIPPED_NO_TRIGGER 650
- venue-worsen-k4-per-report: OPTIMIZED 20 [20], QUEUED 74 [74], SKIPPED_COOLDOWN 8521 [8521], SKIPPED_NO_TRIGGER 2595
- venue-worsen-k4-aligned-per-report: OPTIMIZED 20 [20], QUEUED 72 [72], SKIPPED_COOLDOWN 8513 [8513], SKIPPED_NO_TRIGGER 2635
- venue-worsen-k4-fixed30: OPTIMIZED 20 [20], QUEUED 62 [62], SKIPPED_COOLDOWN 2079 [2079], SKIPPED_NO_TRIGGER 649
- venue-worsen-k4-fixed15: OPTIMIZED 20 [20], QUEUED 74 [74], SKIPPED_COOLDOWN 4215 [4215], SKIPPED_NO_TRIGGER 1301
- venue-mild-k1-per-report: OPTIMIZED 16 [16], QUEUED 43 [43], SKIPPED_COOLDOWN 1606 [1606], SKIPPED_NO_TRIGGER 1145
- venue-mild-k4-per-report: OPTIMIZED 15 [15], QUEUED 47 [47], SKIPPED_COOLDOWN 6311 [6311], SKIPPED_NO_TRIGGER 4837
- venue-mild-k4-aligned-per-report: OPTIMIZED 18 [18], QUEUED 48 [48], SKIPPED_COOLDOWN 7259 [7259], SKIPPED_NO_TRIGGER 3915
- venue-mild-k4-fixed30: OPTIMIZED 15 [15], QUEUED 42 [42], SKIPPED_COOLDOWN 1540 [1540], SKIPPED_NO_TRIGGER 1213
- venue-mild-k4-fixed15: OPTIMIZED 15 [15], QUEUED 46 [46], SKIPPED_COOLDOWN 3127 [3127], SKIPPED_NO_TRIGGER 2422
- venue-growth-with-diversity: OPTIMIZED 164 [164], QUEUED 454 [454], SKIPPED_COOLDOWN 1780 [1780], SKIPPED_NO_TRIGGER 812
- venue-worsen-with-diversity: OPTIMIZED 21 [21], QUEUED 61 [61], SKIPPED_COOLDOWN 2078 [2078], SKIPPED_NO_TRIGGER 650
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
- venue-growth-k1-per-report: s0: 42.5, 102.5; s1: 40.0, 100.0, 160.0; s2: 36.0, 96.0, 156.0; s3: 40.5, 100.5; s4: 41.0, 101.0; s5: 40.5, 100.5; s6: 45.0, 105.0; s7: 43.5, 103.5; s8: 38.0, 98.0, 158.0; s9: 39.0, 99.0, 159.0
- venue-growth-k4-per-report (vs venue-growth-k1-per-report: [0, 0, 6, 1, 0, 0, 4, 0, 0, 5]): s0: 41.5, 101.5; s1: 39.4, 99.4, 159.4; s2: 39.0, 99.0, 159.0; s3: 39.5, 99.5, 159.5; s4: 40.2, 100.2; s5: 41.2, 101.2; s6: 48.5, 108.5; s7: 43.0, 103.0; s8: 38.1, 98.1, 158.1; s9: 40.9, 100.9
- venue-growth-k4-aligned-per-report (vs venue-growth-k1-per-report: [0, 6, 0, 0, 0, 0, 0, 0, 0, 0]): s0: 42.5, 102.5; s1: 36.5, 96.5, 156.5; s2: 36.5, 96.5, 156.5; s3: 41.0, 101.0; s4: 41.5, 101.5; s5: 40.5, 100.5; s6: 45.0, 105.0; s7: 44.0, 104.0; s8: 38.5, 98.5, 158.5; s9: 39.0, 99.0, 159.0
- venue-growth-k4-fixed30 (vs venue-growth-k1-per-report: [0, 0, 6, 1, 1, 0, 4, 0, 0, 5]): s0: 41.5, 101.5; s1: 39.5, 99.5, 159.5; s2: 39.0, 99.0, 159.0; s3: 39.5, 99.5, 159.5; s4: 40.0, 100.0, 160.0; s5: 41.0, 101.0; s6: 48.5, 108.5; s7: 43.0, 103.0; s8: 38.0, 98.0, 158.0; s9: 41.0, 101.0
- venue-growth-k4-fixed15 (vs venue-growth-k1-per-report: [0, 0, 6, 1, 0, 0, 4, 0, 0, 5]): s0: 41.5, 101.5; s1: 39.5, 99.5, 159.5; s2: 39.0, 99.0, 159.0; s3: 39.5, 99.5, 159.5; s4: 40.2, 100.2; s5: 41.2, 101.2; s6: 48.5, 108.5; s7: 43.0, 103.0; s8: 38.2, 98.2, 158.2; s9: 41.0, 101.0
- venue-worsen-k1-per-report: s0: 34.0, 94.0; s1: 31.5, 91.5; s2: 31.5, 91.5; s3: 34.0, 94.0; s4: 35.0, 95.0; s5: 32.0, 92.0; s6: 32.5, 92.5; s7: 31.0, 91.0; s8: 30.5, 90.5; s9: 33.0, 93.0
- venue-worsen-k4-per-report (vs venue-worsen-k1-per-report: [0, 0, 0, 0, 4, 0, 4, 0, 0, 0]): s0: 34.1, 94.1; s1: 31.6, 91.6; s2: 31.9, 91.9; s3: 33.5, 93.5; s4: 33.6, 93.6; s5: 33.0, 93.0; s6: 31.4, 91.4; s7: 30.4, 90.4; s8: 31.5, 91.5; s9: 33.4, 93.4
- venue-worsen-k4-aligned-per-report (vs venue-worsen-k1-per-report: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]): s0: 34.0, 94.0; s1: 32.0, 92.0; s2: 32.0, 92.0; s3: 34.0, 94.0; s4: 35.0, 95.0; s5: 32.5, 92.5; s6: 33.0, 93.0; s7: 31.5, 91.5; s8: 31.0, 91.0; s9: 33.5, 93.5
- venue-worsen-k4-fixed30 (vs venue-worsen-k1-per-report: [0, 0, 0, 0, 4, 0, 0, 0, 0, 0]): s0: 34.0, 94.0; s1: 31.5, 91.5; s2: 32.0, 92.0; s3: 33.5, 93.5; s4: 33.5, 93.5; s5: 33.0, 93.0; s6: 31.5, 91.5; s7: 30.5, 90.5; s8: 31.5, 91.5; s9: 33.5, 93.5
- venue-worsen-k4-fixed15 (vs venue-worsen-k1-per-report: [0, 0, 0, 0, 4, 0, 0, 0, 0, 0]): s0: 34.2, 94.2; s1: 31.8, 91.8; s2: 32.0, 92.0; s3: 33.5, 93.5; s4: 33.8, 93.8; s5: 33.0, 93.0; s6: 31.5, 91.5; s7: 30.5, 90.5; s8: 31.5, 91.5; s9: 33.5, 93.5
- venue-mild-k1-per-report: s0: 42.5, 102.5; s1: 40.0, 100.0; s2: 36.0; s3: 40.5; s4: 41.0; s5: 40.5, 100.5; s6: 45.0, 105.0; s7: 43.5, 103.5; s8: 38.0; s9: 39.0, 99.0
- venue-mild-k4-per-report (vs venue-mild-k1-per-report: [1, 0, 2, 1, 0, 0, 3, 0, 0, 4]): s0: 41.5; s1: 39.4, 99.4; s2: 39.0; s3: 39.5, 99.5; s4: 40.2; s5: 41.2, 101.2; s6: 48.5; s7: 43.0, 103.0; s8: 38.1; s9: 40.9, 100.9
- venue-mild-k4-aligned-per-report (vs venue-mild-k1-per-report: [0, 4, 0, 0, 1, 0, 0, 0, 1, 0]): s0: 42.5, 102.5; s1: 36.5, 96.5; s2: 36.5; s3: 41.0; s4: 41.5, 101.5; s5: 40.5, 100.5; s6: 45.0, 105.0; s7: 44.0, 104.0; s8: 38.5, 98.5; s9: 39.0, 99.0
- venue-mild-k4-fixed30 (vs venue-mild-k1-per-report: [1, 0, 2, 1, 0, 0, 3, 0, 0, 4]): s0: 41.5; s1: 39.5, 99.5; s2: 39.0; s3: 39.5, 99.5; s4: 40.0; s5: 41.0, 101.0; s6: 48.5; s7: 43.0, 103.0; s8: 38.0; s9: 41.0, 101.0
- venue-mild-k4-fixed15 (vs venue-mild-k1-per-report: [1, 0, 2, 1, 0, 0, 3, 0, 0, 4]): s0: 41.5; s1: 39.5, 99.5; s2: 39.0; s3: 39.5, 99.5; s4: 40.2; s5: 41.2, 101.2; s6: 48.5; s7: 43.0, 103.0; s8: 38.2; s9: 41.0, 101.0
- venue-growth-with-diversity: s0: 42.5, 59.5, 65.0, 70.5, 76.0, 81.5, 87.0, 92.5, 98.0, 103.5, 109.0, 114.5, 120.0, 125.5, 131.0, 136.5, 142.0; s1: 40.0, 59.5, 65.0, 70.5, 76.0, 81.5, 87.0, 92.5, 98.0, 103.5, 109.0, 114.5, 120.0, 125.5, 131.0, 136.5, 142.0; s2: 36.0, 60.0, 65.5, 71.0, 77.5, 83.0, 88.5, 94.0, 99.5, 105.0, 110.5, 116.0, 121.5, 127.0, 132.5, 138.0, 143.5; s3: 40.5, 61.5, 67.5, 73.0, 78.5, 84.0, 89.5, 95.0, 100.5, 106.0, 111.5, 117.0, 122.5, 128.0, 133.5, 139.0, 144.5; s4: 41.0, 57.5, 63.0, 68.5, 78.0, 83.5, 89.0, 94.5, 100.0, 105.5, 111.0, 116.5, 122.0, 127.5, 133.0, 138.5, 144.0; s5: 40.5, 76.5, 82.0, 87.5, 93.0, 98.5, 104.0, 109.5, 115.0, 120.5, 126.0, 131.5, 137.0, 142.5; s6: 45.0, 54.0, 64.5, 70.5, 76.0, 81.5, 87.0, 92.5, 98.0, 103.5, 109.0, 114.5, 120.0, 125.5, 131.0, 136.5, 142.0; s7: 43.5, 63.5, 69.0, 74.5, 80.0, 85.5, 91.0, 96.5, 102.0, 107.5, 113.0, 118.5, 124.0, 129.5, 135.0, 140.5; s8: 38.0, 64.0, 69.5, 75.0, 80.5, 86.0, 91.5, 97.0, 102.5, 108.0, 113.5, 119.0, 124.5, 130.0, 135.5, 141.0; s9: 39.0, 68.5, 74.0, 79.5, 85.0, 90.5, 96.0, 101.5, 107.0, 112.5, 118.0, 123.5, 129.0, 134.5, 140.0, 145.5
- venue-worsen-with-diversity: s0: 34.0, 66.5, 126.5; s1: 31.5, 91.5; s2: 31.5, 91.5; s3: 34.0, 94.0; s4: 35.0, 95.0; s5: 32.0, 92.0; s6: 32.5, 92.5; s7: 31.0, 91.0; s8: 30.5, 90.5; s9: 33.0, 93.0
- school-steady-noise: s0: none; s1: none; s2: none; s3: none; s4: none
