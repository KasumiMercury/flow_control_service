# surge latency study: base, surge-recent, hold-pause, surge-recent+hold-pause, segments

20 seeds per scenario. Times are minutes from the onset. Delay cells are median [p10-p90] over the runs that fired.

## Summary

| row | base | surge-recent | hold-pause | surge-recent+hold-pause | segments |
|---|---|---|---|---|---|
| standing, 4 h history: delay | 12.2 [10.5-14.0] | 8.0 [6.5-11.0] | 12.0 [10.5-14.0] | 8.0 [6.5-11.0] | 7.5 [6.5-10.0] |
| standing, 15 min history: delay | 12.0 [10.5-13.5] | 8.0 [6.5-10.5] | 12.0 [10.5-13.5] | 8.0 [6.5-10.5] | 10.2 [6.5-30.5] |
| standing, 0 min history: delay | 11.8 [10.5-15.0] | 7.5 [6.5-9.5] | 11.8 [10.0-14.0] | 7.5 [6.5-9.5] | 12.0 [5.0-19.0] |
| standing, onset 5 min after a cold start: delay | 6.5 [6.0-7.0] | 6.5 [6.0-7.0] | 6.5 [6.0-7.0] | 6.5 [6.0-7.0] | 0.8 [0.5-3.5] |
| flow only 4x/15 min, 4 h: delay | 13.8 [11.5-17.0] | 13.2 [11.0-15.5] | 12.5 [10.0-13.5] | 10.5 [7.5-11.0] | 8.5 [7.0-10.0] |
| flow only 4x/15 min, 15 min history: delay | 16.0 [14.0-17.5] | 16.0 [11.5-17.5] | 12.5 [11.0-14.5] | 10.5 [8.5-12.5] | 10.8 [8.0-20.5] |
| flow only 4x/15 min, 15 min history: miss | 10/20 | 8/20 | 0/20 | 0/20 | 0/20 |
| flow only 4x/15 min, 0 min history: delay | 15.5 [12.0-16.0] | 15.5 [12.0-16.0] | 12.5 [9.5-13.5] | 10.5 [8.5-12.5] | 15.0 [7.0-35.5] |
| flow only 4x/15 min, 0 min history: miss | 13/20 | 13/20 | 0/20 | 0/20 | 0/20 |
| flow only 3x step: delay | 6.0 [5.5-7.5] | 6.0 [5.5-6.5] | 6.5 [5.5-9.0] | 5.5 [4.5-6.0] | 3.0 [2.5-3.5] |
| flow only 3x step: miss | 7/20 | 3/20 | 0/20 | 0/20 | 0/20 |
| standing, 2x/15 min: miss | 20/20 | 18/20 | 20/20 | 18/20 | 18/20 |
| standing, 4x/45 min: miss | 20/20 | 17/20 | 20/20 | 17/20 | 16/20 |
| waves with standing: refire min / median | 60.0 / 60.0 | 60.0 / 60.0 | 60.0 / 60.0 | 5.5 / 60.0 | 0.5 / 5.5 |
| plateau with standing: refire min / median | 60.0 / 60.0 | 60.0 / 60.0 | 60.0 / 60.0 | 5.5 / 60.0 | 0.5 / 5.5 |
| plateau with standing: first-fire RI spread | 0.31 (20) | 0.22 (20) | 2.29 (20) | 0.22 (20) | 2.08 (20) |
| venue-persist-plateau: gain over base per seed | median 0.0, min 0.0 (20) | median 4.0, min 1.0 (20) | median 0.0, min 0.0 (20) | median 4.0, min 1.0 (20) | median 4.0, min 1.0 (20) |
| venue-persist-plateau-hist15: gain over base per seed | median 0.0, min 0.0 (20) | median 4.0, min 2.0 (20) | median 0.0, min 0.0 (20) | median 4.0, min 2.0 (20) | median 2.2, min -18.5 (20) |
| venue-persist-plateau-hist0: gain over base per seed | median 0.0, min 0.0 (20) | median 4.8, min 2.0 (20) | median 0.0, min 0.0 (20) | median 4.8, min 2.0 (20) | median -0.5, min -30.0 (20) |
| venue-surge-ramp4: gain over base per seed | median 0.0, min 0.0 (20) | median 0.0, min 0.0 (20) | median 1.8, min 0.0 (20) | median 3.5, min 1.5 (20) | median 5.2, min 2.5 (20) |
| false fires: venue-surge-ramp4-hist0 | 0 | 0 | 0 | 0 | 13 |
| false fires: venue-persist-plateau-hist0 | 0 | 0 | 0 | 0 | 13 |
| false fires: venue-steady-low-p10 | 0 | 0 | 3 | 10 | 11 |
| false fires: venue-steady-cold | 0 | 0 | 0 | 0 | 13 |
| false fires: venue-steady-bursts | 0 | 0 | 0 | 0 | 1 |
| false fires: venue-steady-bursts-hist15 | 0 | 0 | 0 | 0 | 21 |
| false fires: venue-standing-steady-low-p10 | 0 | 4 | 3 | 11 | 14 |
| false fires: venue-standing-j1j2-steady-low-p10 | 8 | 16 | 11 | 24 | 32 |
| false fires: all scenarios | 8 | 20 | 17 | 45 | 118 |

## Comparison

| variant | scenario | runs | false fires | delay median [p10-p90] | miss | fires/run | refire min / median | first-fire RI spread (n) | steady edge-cycles: surge skipped / surge / established / both (worst edge) |
|---|---|---|---|---|---|---|---|---|---|
| base | venue-persist-k1-per-report | 20 | 0 | 12.2 [10.5-14.0] | 0/20 | 1.70 | 60.0 / 60.0 | 0.31 (20) | - |
| hold-pause | venue-persist-k1-per-report | 20 | 0 | 12.0 [10.5-14.0] | 0/20 | 1.60 | 60.0 / 60.0 | 2.29 (20) | - |
| segments | venue-persist-k1-per-report | 20 | 0 | 7.5 [6.5-10.0] | 0/20 | 3.90 | 0.5 / 5.5 | 2.08 (20) | - |
| surge-recent | venue-persist-k1-per-report | 20 | 0 | 8.0 [6.5-11.0] | 0/20 | 1.25 | 60.0 / 60.0 | 0.22 (20) | - |
| surge-recent+hold-pause | venue-persist-k1-per-report | 20 | 0 | 8.0 [6.5-11.0] | 0/20 | 1.30 | 5.5 / 60.0 | 0.22 (20) | - |
| base | venue-persist-plateau | 20 | 0 | 12.2 [10.5-14.0] | 0/20 | 1.80 | 60.0 / 60.0 | 0.31 (20) | - |
| hold-pause | venue-persist-plateau | 20 | 0 | 12.0 [10.5-14.0] | 0/20 | 1.80 | 60.0 / 60.0 | 2.29 (20) | - |
| segments | venue-persist-plateau | 20 | 0 | 7.5 [6.5-10.0] | 0/20 | 3.80 | 0.5 / 5.5 | 2.08 (20) | - |
| surge-recent | venue-persist-plateau | 20 | 0 | 8.0 [6.5-11.0] | 0/20 | 1.50 | 60.0 / 60.0 | 0.22 (20) | - |
| surge-recent+hold-pause | venue-persist-plateau | 20 | 0 | 8.0 [6.5-11.0] | 0/20 | 1.55 | 5.5 / 60.0 | 0.22 (20) | - |
| base | venue-persist-plateau-cold5 | 20 | 0 | 6.5 [6.0-7.0] | 0/20 | 1.00 | - | 0.27 (20) | - |
| hold-pause | venue-persist-plateau-cold5 | 20 | 0 | 6.5 [6.0-7.0] | 0/20 | 1.00 | - | 0.27 (20) | - |
| segments | venue-persist-plateau-cold5 | 20 | 0 | 0.8 [0.5-3.5] | 0/20 | 1.85 | 7.0 / 11.0 | 2.71 (20) | - |
| surge-recent | venue-persist-plateau-cold5 | 20 | 0 | 6.5 [6.0-7.0] | 0/20 | 1.00 | - | 0.27 (20) | - |
| surge-recent+hold-pause | venue-persist-plateau-cold5 | 20 | 0 | 6.5 [6.0-7.0] | 0/20 | 1.00 | - | 0.27 (20) | - |
| base | venue-persist-plateau-hist0 | 20 | 0 | 11.8 [10.5-15.0] | 0/20 | 1.00 | - | 0.12 (20) | - |
| hold-pause | venue-persist-plateau-hist0 | 20 | 0 | 11.8 [10.0-14.0] | 0/20 | 1.00 | - | 1.59 (20) | - |
| segments | venue-persist-plateau-hist0 | 20 | 13 | 12.0 [5.0-19.0] | 0/20 | 2.30 | 0.5 / 18.0 | 2.98 (20) | - |
| surge-recent | venue-persist-plateau-hist0 | 20 | 0 | 7.5 [6.5-9.5] | 0/20 | 1.00 | - | 0.14 (20) | - |
| surge-recent+hold-pause | venue-persist-plateau-hist0 | 20 | 0 | 7.5 [6.5-9.5] | 0/20 | 1.05 | 9.5 / 9.5 | 0.14 (20) | - |
| base | venue-persist-plateau-hist15 | 20 | 0 | 12.0 [10.5-13.5] | 0/20 | 1.00 | - | 0.16 (20) | - |
| hold-pause | venue-persist-plateau-hist15 | 20 | 0 | 12.0 [10.5-13.5] | 0/20 | 1.00 | - | 1.95 (20) | - |
| segments | venue-persist-plateau-hist15 | 20 | 0 | 10.2 [6.5-30.5] | 0/20 | 2.15 | 0.5 / 0.5 | 2.65 (20) | - |
| surge-recent | venue-persist-plateau-hist15 | 20 | 0 | 8.0 [6.5-10.5] | 0/20 | 1.00 | - | 0.15 (20) | - |
| surge-recent+hold-pause | venue-persist-plateau-hist15 | 20 | 0 | 8.0 [6.5-10.5] | 0/20 | 1.00 | - | 0.15 (20) | - |
| base | venue-standing-j1j2-steady-low-p10 | 20 | 8 | - | - | 0.40 | 60.0 / 60.0 | 1.30 (7) | 0 (in_j1 0) / 203 (j1_j2 178) / 858 (j1_j2 858) / 10 (j1_j2 10) of 33740 |
| hold-pause | venue-standing-j1j2-steady-low-p10 | 20 | 11 | - | - | 0.55 | 60.0 / 60.0 | 1.22 (10) | 0 (in_j1 0) / 203 (j1_j2 178) / 1044 (j1_j2 937) / 13 (j1_j2 13) of 33740 |
| segments | venue-standing-j1j2-steady-low-p10 | 20 | 32 | - | - | 1.60 | 3.0 / 60.0 | 2.22 (17) | 0 (in_j1 0) / 742 (j1_j2 424) / 1223 (j1_j2 1143) / 115 (j1_j2 105) of 33740 |
| surge-recent | venue-standing-j1j2-steady-low-p10 | 20 | 16 | - | - | 0.80 | 60.0 / 60.0 | 1.48 (15) | 0 (in_j1 0) / 742 (j1_j2 424) / 787 (j1_j2 787) / 18 (j1_j2 18) of 33740 |
| surge-recent+hold-pause | venue-standing-j1j2-steady-low-p10 | 20 | 24 | - | - | 1.20 | 60.0 / 60.0 | 2.12 (19) | 0 (in_j1 0) / 742 (j1_j2 424) / 958 (j1_j2 855) / 26 (j1_j2 22) of 33740 |
| base | venue-standing-steady-flow | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 746 (j1_hallA 746) / 0 (in_j1 0) of 33740 |
| hold-pause | venue-standing-steady-flow | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 778 (j1_hallA 774) / 0 (in_j1 0) of 33740 |
| segments | venue-standing-steady-flow | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 20 (j1_j2 20) / 939 (j1_hallA 935) / 0 (in_j1 0) of 33740 |
| surge-recent | venue-standing-steady-flow | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 20 (j1_j2 20) / 746 (j1_hallA 746) / 0 (in_j1 0) of 33740 |
| surge-recent+hold-pause | venue-standing-steady-flow | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 20 (j1_j2 20) / 778 (j1_hallA 774) / 0 (in_j1 0) of 33740 |
| base | venue-standing-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 203 (j1_j2 178) / 859 (j1_hallA 859) / 0 (in_j1 0) of 33740 |
| hold-pause | venue-standing-steady-low-p10 | 20 | 3 | - | - | 0.15 | - | 1.84 (3) | 0 (in_j1 0) / 203 (j1_j2 178) / 1059 (j1_hallA 942) / 3 (j1_j2 3) of 33740 |
| segments | venue-standing-steady-low-p10 | 20 | 14 | - | - | 0.70 | 60.0 / 60.0 | 2.61 (11) | 0 (in_j1 0) / 742 (j1_j2 424) / 1204 (j1_hallA 1079) / 29 (j1_j2 13) of 33740 |
| surge-recent | venue-standing-steady-low-p10 | 20 | 4 | - | - | 0.20 | 60.0 / 60.0 | 0.05 (3) | 0 (in_j1 0) / 742 (j1_j2 424) / 823 (j1_hallA 823) / 4 (j1_hallA 4) of 33740 |
| surge-recent+hold-pause | venue-standing-steady-low-p10 | 20 | 11 | - | - | 0.55 | 60.0 / 76.0 | 2.92 (8) | 0 (in_j1 0) / 742 (j1_j2 424) / 1016 (j1_hallA 904) / 12 (j1_j2 5) of 33740 |
| base | venue-steady-bursts | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| hold-pause | venue-steady-bursts | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 4 (j1_j2 4) / 0 (in_j1 0) of 33740 |
| segments | venue-steady-bursts | 20 | 1 | - | - | 0.05 | - | - | 0 (in_j1 0) / 146 (j1_hallA 72) / 9 (j1_hallA 5) / 5 (j1_hallA 5) of 33740 |
| surge-recent | venue-steady-bursts | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 146 (j1_hallA 72) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| surge-recent+hold-pause | venue-steady-bursts | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 146 (j1_hallA 72) / 4 (j1_j2 4) / 0 (in_j1 0) of 33740 |
| base | venue-steady-bursts-hist15 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 8 (j1_j2 4) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| hold-pause | venue-steady-bursts-hist15 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 8 (j1_j2 4) / 1 (j1_j2 1) / 0 (in_j1 0) of 33740 |
| segments | venue-steady-bursts-hist15 | 20 | 21 | - | - | 1.05 | 60.0 / 60.0 | 2.26 (16) | 0 (in_j1 0) / 351 (hallA_j2 155) / 263 (hallA_j2 129) / 77 (hallA_j2 39) of 33740 |
| surge-recent | venue-steady-bursts-hist15 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 351 (hallA_j2 155) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| surge-recent+hold-pause | venue-steady-bursts-hist15 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 351 (hallA_j2 155) / 1 (j1_j2 1) / 0 (in_j1 0) of 33740 |
| base | venue-steady-cold | 20 | 0 | - | - | 0.00 | - | - | 142 (j1_j2 22) / 798 (j1_j2 152) / 0 (in_j1 0) / 0 (in_j1 0) of 33600 |
| hold-pause | venue-steady-cold | 20 | 0 | - | - | 0.00 | - | - | 142 (j1_j2 22) / 798 (j1_j2 152) / 7 (j1_j2 7) / 0 (in_j1 0) of 33600 |
| segments | venue-steady-cold | 20 | 13 | - | - | 0.65 | - | 2.68 (13) | 1400 (in_j1 200) / 468 (j1_j2 98) / 65 (j1_j2 45) / 45 (j1_j2 28) of 33600 |
| surge-recent | venue-steady-cold | 20 | 0 | - | - | 0.00 | - | - | 1400 (in_j1 200) / 468 (j1_j2 98) / 0 (in_j1 0) / 0 (in_j1 0) of 33600 |
| surge-recent+hold-pause | venue-steady-cold | 20 | 0 | - | - | 0.00 | - | - | 1400 (in_j1 200) / 468 (j1_j2 98) / 7 (j1_j2 7) / 0 (in_j1 0) of 33600 |
| base | venue-steady-dip | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 38 (j1_hallA 19) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| hold-pause | venue-steady-dip | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 38 (j1_hallA 19) / 4 (j1_j2 4) / 0 (in_j1 0) of 33740 |
| segments | venue-steady-dip | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 32 (j1_j2 20) / 4 (j1_j2 4) / 0 (in_j1 0) of 33740 |
| surge-recent | venue-steady-dip | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 32 (j1_j2 20) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| surge-recent+hold-pause | venue-steady-dip | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 32 (j1_j2 20) / 4 (j1_j2 4) / 0 (in_j1 0) of 33740 |
| base | venue-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 203 (j1_j2 178) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| hold-pause | venue-steady-low-p10 | 20 | 3 | - | - | 0.15 | - | 1.84 (3) | 0 (in_j1 0) / 203 (j1_j2 178) / 148 (j1_j2 41) / 3 (j1_j2 3) of 33740 |
| segments | venue-steady-low-p10 | 20 | 11 | - | - | 0.55 | 88.0 / 88.0 | 2.76 (10) | 0 (in_j1 0) / 742 (j1_j2 424) / 150 (j1_j2 70) / 23 (j1_j2 13) of 33740 |
| surge-recent | venue-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 742 (j1_j2 424) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| surge-recent+hold-pause | venue-steady-low-p10 | 20 | 10 | - | - | 0.50 | 76.0 / 76.2 | 2.92 (8) | 0 (in_j1 0) / 742 (j1_j2 424) / 143 (j1_j2 40) / 9 (j1_j2 5) of 33740 |
| base | venue-steady-noise | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| hold-pause | venue-steady-noise | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 4 (j1_j2 4) / 0 (in_j1 0) of 33740 |
| segments | venue-steady-noise | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 20 (j1_j2 20) / 4 (j1_j2 4) / 0 (in_j1 0) of 33740 |
| surge-recent | venue-steady-noise | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 20 (j1_j2 20) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| surge-recent+hold-pause | venue-steady-noise | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 20 (j1_j2 20) / 4 (j1_j2 4) / 0 (in_j1 0) of 33740 |
| base | venue-surge-ramp2-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| hold-pause | venue-surge-ramp2-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| segments | venue-surge-ramp2-standing | 20 | 0 | 15.5 [15.0-15.0] | 18/20 | 0.10 | - | 0.09 (2) | - |
| surge-recent | venue-surge-ramp2-standing | 20 | 0 | 15.5 [15.0-15.0] | 18/20 | 0.10 | - | 0.09 (2) | - |
| surge-recent+hold-pause | venue-surge-ramp2-standing | 20 | 0 | 15.5 [15.0-15.0] | 18/20 | 0.10 | - | 0.09 (2) | - |
| base | venue-surge-ramp4 | 20 | 0 | 13.8 [11.5-17.0] | 0/20 | 1.00 | - | 2.41 (20) | - |
| hold-pause | venue-surge-ramp4 | 20 | 0 | 12.5 [10.0-13.5] | 0/20 | 1.00 | - | 1.71 (20) | - |
| segments | venue-surge-ramp4 | 20 | 0 | 8.5 [7.0-10.0] | 0/20 | 1.70 | 5.5 / 10.0 | 2.37 (20) | - |
| surge-recent | venue-surge-ramp4 | 20 | 0 | 13.2 [11.0-15.5] | 0/20 | 1.00 | - | 2.52 (20) | - |
| surge-recent+hold-pause | venue-surge-ramp4 | 20 | 0 | 10.5 [7.5-11.0] | 0/20 | 1.00 | - | 2.30 (20) | - |
| base | venue-surge-ramp4-hist0 | 20 | 0 | 15.5 [12.0-16.0] | 13/20 | 0.35 | - | 1.64 (7) | - |
| hold-pause | venue-surge-ramp4-hist0 | 20 | 0 | 12.5 [9.5-13.5] | 0/20 | 1.00 | - | 1.71 (20) | - |
| segments | venue-surge-ramp4-hist0 | 20 | 13 | 15.0 [7.0-35.5] | 0/20 | 2.15 | 0.5 / 39.0 | 2.83 (20) | - |
| surge-recent | venue-surge-ramp4-hist0 | 20 | 0 | 15.5 [12.0-16.0] | 13/20 | 0.35 | - | 1.64 (7) | - |
| surge-recent+hold-pause | venue-surge-ramp4-hist0 | 20 | 0 | 10.5 [8.5-12.5] | 0/20 | 1.05 | 6.0 / 6.0 | 1.90 (20) | - |
| base | venue-surge-ramp4-hist15 | 20 | 0 | 16.0 [14.0-17.5] | 10/20 | 0.50 | - | 2.21 (10) | - |
| hold-pause | venue-surge-ramp4-hist15 | 20 | 0 | 12.5 [11.0-14.5] | 0/20 | 1.00 | - | 2.32 (20) | - |
| segments | venue-surge-ramp4-hist15 | 20 | 0 | 10.8 [8.0-20.5] | 0/20 | 1.30 | 0.5 / 5.0 | 2.58 (20) | - |
| surge-recent | venue-surge-ramp4-hist15 | 20 | 0 | 16.0 [11.5-17.5] | 8/20 | 0.60 | - | 2.34 (12) | - |
| surge-recent+hold-pause | venue-surge-ramp4-hist15 | 20 | 0 | 10.5 [8.5-12.5] | 0/20 | 1.00 | - | 1.66 (20) | - |
| base | venue-surge-slow45-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| hold-pause | venue-surge-slow45-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| segments | venue-surge-slow45-standing | 20 | 0 | 16.5 [15.0-17.0] | 16/20 | 0.20 | - | 0.81 (4) | - |
| surge-recent | venue-surge-slow45-standing | 20 | 0 | 16.0 [15.0-16.0] | 17/20 | 0.15 | - | 0.05 (3) | - |
| surge-recent+hold-pause | venue-surge-slow45-standing | 20 | 0 | 16.0 [15.0-16.0] | 17/20 | 0.15 | - | 0.05 (3) | - |
| base | venue-surge-step3 | 20 | 0 | 6.0 [5.5-7.5] | 7/20 | 0.65 | - | 2.14 (13) | - |
| hold-pause | venue-surge-step3 | 20 | 0 | 6.5 [5.5-9.0] | 0/20 | 1.00 | - | 2.46 (20) | - |
| segments | venue-surge-step3 | 20 | 0 | 3.0 [2.5-3.5] | 0/20 | 1.40 | 0.5 / 1.2 | 2.58 (20) | - |
| surge-recent | venue-surge-step3 | 20 | 0 | 6.0 [5.5-6.5] | 3/20 | 0.85 | - | 2.77 (17) | - |
| surge-recent+hold-pause | venue-surge-step3 | 20 | 0 | 5.5 [4.5-6.0] | 0/20 | 1.00 | - | 2.58 (20) | - |

## Attribution

| variant | scenario | runs | fire (median) | miss | surge first on | (a) first on | (a) established first | (a) and surge first together | last true at fire | (a) last part | (a) restarts before the run that fired (median) | miss reasons | skipped share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base | venue-surge-ramp4 | 20 | 13.8 | 0/20 | 12.5 | 4.0 | 13.2 | 12.5 | stagnation 16, surge 2, same cycle 2 | delta 20 | 2.0 | - | 0.00 |
| base | venue-surge-step3 | 20 | 6.0 | 7/20 | 6.5 | 0.5 | 6.0 (3 never) | 6.5 | surge 6, stagnation 5, same cycle 2 | delta 13 | 0.0 | never together 4, not established 3 | 0.00 |
| base | venue-surge-ramp4-hist15 | 20 | 16.0 | 10/20 | 12.5 | 4.2 | 16.0 (8 never) | 12.5 | stagnation 10 | delta 10 | 3.0 | not established 8, never together 2 | 0.00 |
| base | venue-surge-ramp4-hist0 | 20 | 15.5 | 13/20 | 12.5 | 4.0 | 15.5 (13 never) | 12.5 | stagnation 6, surge 1 | delta 7 | 2.0 | not established 13 | 0.00 |
| base | venue-persist-plateau | 20 | 12.2 | 0/20 | 12.0 | 1.5 | 6.5 | 12.0 | surge 19, stagnation 1 | delta 20 | 0.0 | - | 0.00 |
| base | venue-persist-plateau-hist15 | 20 | 12.0 | 0/20 | 12.0 | 1.5 | 6.5 | 12.0 | surge 20 | delta 20 | 0.0 | - | 0.00 |
| base | venue-persist-plateau-hist0 | 20 | 11.8 | 0/20 | 11.8 | 1.5 | 6.5 | 11.8 | surge 20 | delta 20 | 0.0 | - | 0.00 |
| base | venue-persist-plateau-cold5 | 20 | 6.5 | 0/20 | 0.0 | 1.5 | 6.5 | 2.0 | stagnation 19, surge 1 | delta 20 | 0.0 | - | 0.00 |
| base | venue-surge-ramp2-standing | 20 | - | 20/20 | - (20 never) | 1.5 | 6.5 | - (20 never) | - | - | - | no surge 20 | 0.00 |
| base | venue-surge-slow45-standing | 20 | - | 20/20 | - (20 never) | 1.5 | 6.5 | - (20 never) | - | - | - | no surge 20 | 0.00 |
| base | venue-persist-k1-per-report | 20 | 12.2 | 0/20 | 12.0 | 1.5 | 6.5 | 12.0 | surge 19, stagnation 1 | delta 20 | 0.0 | - | 0.00 |
| surge-recent | venue-surge-ramp4 | 20 | 13.2 | 0/20 | 8.0 | 4.0 | 13.2 | 8.0 | stagnation 20 | delta 20 | 2.0 | - | 0.00 |
| surge-recent | venue-surge-step3 | 20 | 6.0 | 3/20 | 3.0 | 0.5 | 6.0 (3 never) | 3.0 | stagnation 17 | delta 17 | 0.0 | not established 3 | 0.00 |
| surge-recent | venue-surge-ramp4-hist15 | 20 | 16.0 | 8/20 | 8.8 | 4.2 | 16.0 (8 never) | 8.8 | stagnation 12 | delta 12 | 2.5 | not established 8 | 0.00 |
| surge-recent | venue-surge-ramp4-hist0 | 20 | 15.5 | 13/20 | 7.8 | 4.0 | 15.5 (13 never) | 8.0 | stagnation 7 | delta 7 | 2.0 | not established 13 | 0.00 |
| surge-recent | venue-persist-plateau | 20 | 8.0 | 0/20 | 7.5 | 1.5 | 6.5 | 7.5 | surge 17, same cycle 3 | delta 20 | 0.0 | - | 0.00 |
| surge-recent | venue-persist-plateau-hist15 | 20 | 8.0 | 0/20 | 7.8 | 1.5 | 6.5 | 7.8 | surge 16, stagnation 3, same cycle 1 | delta 20 | 0.0 | - | 0.00 |
| surge-recent | venue-persist-plateau-hist0 | 20 | 7.5 | 0/20 | 6.8 | 1.5 | 6.5 | 6.8 | surge 14, stagnation 5, same cycle 1 | delta 20 | 0.0 | - | 0.00 |
| surge-recent | venue-persist-plateau-cold5 | 20 | 6.5 | 0/20 | 0.5 | 1.5 | 6.5 | 2.0 | stagnation 19, same cycle 1 | delta 20 | 0.0 | - | 0.01 |
| surge-recent | venue-surge-ramp2-standing | 20 | 15.5 | 18/20 | 15.0 (17 never) | 1.5 | 6.5 | 15.0 (17 never) | surge 2 | delta 2 | 0.0 | no surge 17, never together 1 | 0.00 |
| surge-recent | venue-surge-slow45-standing | 20 | 16.0 | 17/20 | 16.0 (15 never) | 1.5 | 6.5 | 16.0 (15 never) | surge 3 | delta 3 | 0.0 | no surge 15, never together 2 | 0.00 |
| surge-recent | venue-persist-k1-per-report | 20 | 8.0 | 0/20 | 7.5 | 1.5 | 6.5 | 7.5 | surge 17, same cycle 3 | delta 20 | 0.0 | - | 0.00 |
| hold-pause | venue-surge-ramp4 | 20 | 12.5 | 0/20 | 12.5 | 4.0 | 10.0 | 12.5 | surge 16, same cycle 4 | delta 19, p90 1 | 0.0 | - | 0.00 |
| hold-pause | venue-surge-step3 | 20 | 6.5 | 0/20 | 6.5 | 0.5 | 5.5 | 6.5 | surge 10, stagnation 6, same cycle 4 | delta 20 | 0.0 | - | 0.00 |
| hold-pause | venue-surge-ramp4-hist15 | 20 | 12.5 | 0/20 | 12.5 | 4.2 | 10.5 | 12.5 | surge 12, same cycle 5, stagnation 3 | delta 20 | 0.0 | - | 0.00 |
| hold-pause | venue-surge-ramp4-hist0 | 20 | 12.5 | 0/20 | 12.5 | 4.0 | 10.5 | 12.5 | surge 17, stagnation 2, same cycle 1 | delta 20 | 0.0 | - | 0.00 |
| hold-pause | venue-persist-plateau | 20 | 12.0 | 0/20 | 12.0 | 1.5 | 6.5 | 12.0 | surge 20 | delta 15, p90 5 | 0.0 | - | 0.00 |
| hold-pause | venue-persist-plateau-hist15 | 20 | 12.0 | 0/20 | 12.0 | 1.5 | 6.5 | 12.0 | surge 15, same cycle 3, stagnation 2 | delta 20 | 0.0 | - | 0.00 |
| hold-pause | venue-persist-plateau-hist0 | 20 | 11.8 | 0/20 | 11.8 | 1.5 | 6.5 | 11.8 | surge 15, same cycle 5 | delta 20 | 0.0 | - | 0.00 |
| hold-pause | venue-persist-plateau-cold5 | 20 | 6.5 | 0/20 | 0.0 | 1.5 | 6.5 | 2.0 | stagnation 19, surge 1 | delta 20 | 0.0 | - | 0.00 |
| hold-pause | venue-surge-ramp2-standing | 20 | - | 20/20 | - (20 never) | 1.5 | 6.5 | - (20 never) | - | - | - | no surge 20 | 0.00 |
| hold-pause | venue-surge-slow45-standing | 20 | - | 20/20 | - (20 never) | 1.5 | 6.5 | - (20 never) | - | - | - | no surge 20 | 0.00 |
| hold-pause | venue-persist-k1-per-report | 20 | 12.0 | 0/20 | 12.0 | 1.5 | 6.5 | 12.0 | surge 20 | delta 15, p90 5 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-surge-ramp4 | 20 | 10.5 | 0/20 | 8.0 | 4.0 | 10.0 | 8.0 | stagnation 15, surge 4, same cycle 1 | delta 19, p90 1 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-surge-step3 | 20 | 5.5 | 0/20 | 3.0 | 0.5 | 5.5 | 3.0 | stagnation 20 | delta 20 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-surge-ramp4-hist15 | 20 | 10.5 | 0/20 | 8.8 | 4.2 | 10.5 | 8.8 | stagnation 17, same cycle 2, surge 1 | delta 20 | 0.5 | - | 0.00 |
| surge-recent+hold-pause | venue-surge-ramp4-hist0 | 20 | 10.5 | 0/20 | 7.8 | 4.0 | 10.5 | 8.0 | stagnation 16, same cycle 4 | delta 20 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-persist-plateau | 20 | 8.0 | 0/20 | 7.5 | 1.5 | 6.5 | 7.5 | surge 17, same cycle 3 | delta 20 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-persist-plateau-hist15 | 20 | 8.0 | 0/20 | 7.8 | 1.5 | 6.5 | 7.8 | surge 16, stagnation 3, same cycle 1 | delta 20 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-persist-plateau-hist0 | 20 | 7.5 | 0/20 | 6.8 | 1.5 | 6.5 | 6.8 | surge 14, stagnation 5, same cycle 1 | delta 20 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-persist-plateau-cold5 | 20 | 6.5 | 0/20 | 0.5 | 1.5 | 6.5 | 2.0 | stagnation 19, same cycle 1 | delta 20 | 0.0 | - | 0.01 |
| surge-recent+hold-pause | venue-surge-ramp2-standing | 20 | 15.5 | 18/20 | 15.0 (17 never) | 1.5 | 6.5 | 15.0 (17 never) | surge 2 | delta 2 | 0.0 | no surge 17, never together 1 | 0.00 |
| surge-recent+hold-pause | venue-surge-slow45-standing | 20 | 16.0 | 17/20 | 16.0 (15 never) | 1.5 | 6.5 | 16.0 (15 never) | surge 3 | delta 3 | 0.0 | no surge 15, never together 2 | 0.00 |
| surge-recent+hold-pause | venue-persist-k1-per-report | 20 | 8.0 | 0/20 | 7.5 | 1.5 | 6.5 | 7.5 | surge 17, same cycle 3 | delta 20 | 0.0 | - | 0.00 |
| segments | venue-surge-ramp4 | 20 | 8.5 | 0/20 | 8.0 | 7.8 | 7.8 | 8.5 | surge 10, same cycle 7, stagnation 3 | delta 20 | 0.0 | - | 0.00 |
| segments | venue-surge-step3 | 20 | 3.0 | 0/20 | 3.0 | 3.0 | 3.0 | 3.0 | same cycle 11, stagnation 6, surge 3 | delta 20 | 0.0 | - | 0.00 |
| segments | venue-surge-ramp4-hist15 | 20 | 10.8 | 0/20 | 8.8 | 8.0 | 8.0 | 9.2 | surge 9, queued trigger 4, same cycle 4, stagnation 3 | delta 16 | 0.0 | - | 0.00 |
| segments | venue-surge-ramp4-hist0 | 20 | 15.0 | 0/20 | 7.8 | 7.5 | 7.5 | 8.2 | surge 10, queued trigger 5, same cycle 3, stagnation 2 | delta 15 | 1.0 | - | 0.00 |
| segments | venue-persist-plateau | 20 | 7.5 | 0/20 | 7.5 | 3.0 | 3.0 | 7.5 | surge 14, stagnation 4, same cycle 2 | delta 20 | 0.0 | - | 0.00 |
| segments | venue-persist-plateau-hist15 | 20 | 10.2 | 0/20 | 7.8 | 3.0 | 3.0 | 8.0 | surge 11, stagnation 4, queued trigger 3, same cycle 2 | delta 17 | 0.0 | - | 0.00 |
| segments | venue-persist-plateau-hist0 | 20 | 12.0 | 0/20 | 6.8 | 3.0 | 3.0 | 7.5 | surge 11, same cycle 4, stagnation 4, queued trigger 1 | delta 19 | 1.0 | - | 0.00 |
| segments | venue-persist-plateau-cold5 | 20 | 0.8 | 0/20 | 0.5 | 3.0 | 3.0 | 3.2 | other edge e_j1_j2 6, same cycle 4, stagnation 3, surge 3, other edge e_j1_hallB 2, other edge e_hallB_j2 2 | delta 10 | 0.0 | - | 0.01 |
| segments | venue-surge-ramp2-standing | 20 | 15.5 | 18/20 | 15.0 (17 never) | 3.5 | 3.5 | 15.5 (18 never) | surge 2 | delta 2 | 0.0 | no surge 17, never together 1 | 0.00 |
| segments | venue-surge-slow45-standing | 20 | 16.5 | 16/20 | 16.0 (15 never) | 3.5 | 3.5 | 16.5 (16 never) | surge 3, same cycle 1 | delta 4 | 0.0 | no surge 15, never together 1 | 0.00 |
| segments | venue-persist-k1-per-report | 20 | 7.5 | 0/20 | 7.5 | 3.0 | 3.0 | 7.5 | surge 14, stagnation 4, same cycle 2 | delta 20 | 0.0 | - | 0.00 |
