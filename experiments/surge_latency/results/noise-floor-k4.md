# surge latency study: base, poisson-floor, residual-floor-resolution

20 seeds per scenario. Times are minutes from the onset. Delay cells are median [p10-p90] over the runs that fired.

## Summary

| row | base | poisson-floor | residual-floor-resolution |
|---|---|---|---|
| standing, 4 h history: delay | 12.2 [10.5-14.0] | 13.2 [12.0-16.0] | 15.0 [12.5-17.5] |
| standing, 0 min history: delay | 11.8 [10.5-15.0] | 13.8 [12.0-16.0] | 14.5 [13.0-16.0] |
| flow only 4x/15 min, 4 h: delay | 13.8 [11.5-17.0] | 15.0 [12.0-17.0] | 15.2 [13.5-17.5] |
| flow only 3x step: delay | 6.0 [5.5-7.5] | 7.0 [5.5-11.0] | 8.0 [6.0-8.0] |
| flow only 3x step: miss | 7/20 | 11/20 | 17/20 |
| plateau with standing: refire min / median | 60.0 / 60.0 | 60.0 / 60.0 | 60.0 / 60.0 |
| plateau with standing: first-fire RI spread | 0.31 (20) | 0.65 (20) | 1.64 (20) |
| venue-persist-plateau: gain over base per seed | median 0.0, min 0.0 (20) | median -1.0, min -3.0 (20) | median -2.5, min -5.5 (20) |
| venue-persist-plateau-hist0: gain over base per seed | median 0.0, min 0.0 (20) | median -1.5, min -4.0 (20) | median -3.0, min -6.0 (17) |
| venue-surge-ramp4: gain over base per seed | median 0.0, min 0.0 (20) | median 0.0, min -4.0 (19) | median -1.0, min -6.5 (14) |
| false fires: venue-standing-j1j2-steady-low-p10 | 8 | 4 | 2 |
| false fires: venue-standing-j1j2-steady-low-p10-k4 | 5 | 1 | 0 |
| false fires: venue-standing-j1j2-steady-low-p10-k4-aligned | 8 | 4 | 2 |
| false fires: all scenarios | 21 | 9 | 4 |

## Comparison

| variant | scenario | runs | false fires | delay median [p10-p90] | miss | fires/run | refire min / median | first-fire RI spread (n) | steady edge-cycles: surge skipped / surge / established / both (worst edge) |
|---|---|---|---|---|---|---|---|---|---|
| base | venue-persist-plateau | 20 | 0 | 12.2 [10.5-14.0] | 0/20 | 1.80 | 60.0 / 60.0 | 0.31 (20) | - |
| poisson-floor | venue-persist-plateau | 20 | 0 | 13.2 [12.0-16.0] | 0/20 | 1.50 | 60.0 / 60.0 | 0.65 (20) | - |
| residual-floor-resolution | venue-persist-plateau | 20 | 0 | 15.0 [12.5-17.5] | 0/20 | 1.30 | 60.0 / 60.0 | 1.64 (20) | - |
| base | venue-persist-plateau-hist0 | 20 | 0 | 11.8 [10.5-15.0] | 0/20 | 1.00 | - | 0.12 (20) | - |
| poisson-floor | venue-persist-plateau-hist0 | 20 | 0 | 13.8 [12.0-16.0] | 0/20 | 1.00 | - | 0.66 (20) | - |
| residual-floor-resolution | venue-persist-plateau-hist0 | 20 | 0 | 14.5 [13.0-16.0] | 3/20 | 0.85 | - | 0.71 (17) | - |
| base | venue-persist-plateau-k4 | 20 | 0 | 12.3 [11.4-14.1] | 0/20 | 1.80 | 60.0 / 60.0 | 0.29 (20) | - |
| poisson-floor | venue-persist-plateau-k4 | 20 | 0 | 13.5 [11.8-16.0] | 0/20 | 1.75 | 60.0 / 60.0 | 0.30 (20) | - |
| residual-floor-resolution | venue-persist-plateau-k4 | 20 | 0 | 14.5 [13.1-17.1] | 0/20 | 1.70 | 60.0 / 60.0 | 0.54 (20) | - |
| base | venue-persist-plateau-k4-aligned | 20 | 0 | 12.5 [11.0-14.5] | 0/20 | 1.80 | 60.0 / 60.0 | 0.69 (20) | - |
| poisson-floor | venue-persist-plateau-k4-aligned | 20 | 0 | 13.5 [12.5-16.0] | 0/20 | 1.50 | 60.0 / 60.0 | 1.35 (20) | - |
| residual-floor-resolution | venue-persist-plateau-k4-aligned | 20 | 0 | 15.2 [13.0-17.5] | 0/20 | 1.30 | 60.0 / 60.0 | 1.03 (20) | - |
| base | venue-standing-j1j2-steady-low-p10 | 20 | 8 | - | - | 0.40 | 60.0 / 60.0 | 1.30 (7) | 0 (in_j1 0) / 203 (j1_j2 178) / 858 (j1_j2 858) / 10 (j1_j2 10) of 33740 |
| poisson-floor | venue-standing-j1j2-steady-low-p10 | 20 | 4 | - | - | 0.20 | 60.0 / 60.0 | 0.32 (3) | 0 (in_j1 0) / 53 (j1_j2 53) / 903 (j1_j2 903) / 4 (j1_j2 4) of 33740 |
| residual-floor-resolution | venue-standing-j1j2-steady-low-p10 | 20 | 2 | - | - | 0.10 | - | 1.07 (2) | 0 (in_j1 0) / 3 (j1_j2 3) / 927 (j1_j2 927) / 2 (j1_j2 2) of 33740 |
| base | venue-standing-j1j2-steady-low-p10-k4 | 20 | 5 | - | - | 0.25 | 60.0 / 60.0 | 2.41 (4) | 0 (in_j1 0) / 658 (j1_j2 497) / 3556 (j1_j2 3556) / 5 (j1_j2 5) of 134540 |
| poisson-floor | venue-standing-j1j2-steady-low-p10-k4 | 20 | 1 | - | - | 0.05 | - | - | 0 (in_j1 0) / 97 (j1_j2 96) / 3704 (j1_j2 3704) / 1 (j1_j2 1) of 134540 |
| residual-floor-resolution | venue-standing-j1j2-steady-low-p10-k4 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 3744 (j1_j2 3744) / 0 (in_j1 0) of 134540 |
| base | venue-standing-j1j2-steady-low-p10-k4-aligned | 20 | 8 | - | - | 0.40 | 60.0 / 60.0 | 1.29 (7) | 0 (in_j1 0) / 825 (j1_j2 719) / 3349 (j1_j2 3349) / 11 (j1_j2 11) of 134960 |
| poisson-floor | venue-standing-j1j2-steady-low-p10-k4-aligned | 20 | 4 | - | - | 0.20 | 60.0 / 60.0 | 0.17 (3) | 0 (in_j1 0) / 206 (j1_j2 206) / 3557 (j1_j2 3557) / 4 (j1_j2 4) of 134960 |
| residual-floor-resolution | venue-standing-j1j2-steady-low-p10-k4-aligned | 20 | 2 | - | - | 0.10 | - | 1.18 (2) | 0 (in_j1 0) / 9 (j1_j2 9) / 3651 (j1_j2 3651) / 2 (j1_j2 2) of 134960 |
| base | venue-standing-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 203 (j1_j2 178) / 859 (j1_hallA 859) / 0 (in_j1 0) of 33740 |
| poisson-floor | venue-standing-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 53 (j1_j2 53) / 859 (j1_hallA 859) / 0 (in_j1 0) of 33740 |
| residual-floor-resolution | venue-standing-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 3 (j1_j2 3) / 859 (j1_hallA 859) / 0 (in_j1 0) of 33740 |
| base | venue-surge-ramp4 | 20 | 0 | 13.8 [11.5-17.0] | 0/20 | 1.00 | - | 2.41 (20) | - |
| poisson-floor | venue-surge-ramp4 | 20 | 0 | 15.0 [12.0-17.0] | 1/20 | 0.95 | - | 1.97 (19) | - |
| residual-floor-resolution | venue-surge-ramp4 | 20 | 0 | 15.2 [13.5-17.5] | 6/20 | 0.70 | - | 1.64 (14) | - |
| base | venue-surge-step3 | 20 | 0 | 6.0 [5.5-7.5] | 7/20 | 0.65 | - | 2.14 (13) | - |
| poisson-floor | venue-surge-step3 | 20 | 0 | 7.0 [5.5-11.0] | 11/20 | 0.45 | - | 1.56 (9) | - |
| residual-floor-resolution | venue-surge-step3 | 20 | 0 | 8.0 [6.0-8.0] | 17/20 | 0.15 | - | 1.00 (3) | - |

## Attribution

| variant | scenario | runs | fire (median) | miss | surge first on | (a) first on | (a) established first | (a) and surge first together | last true at fire | (a) last part | (a) restarts before the run that fired (median) | miss reasons | skipped share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base | venue-persist-plateau | 20 | 12.2 | 0/20 | 12.0 | 1.5 | 6.5 | 12.0 | surge 19, stagnation 1 | delta 20 | 0.0 | - | 0.00 |
| base | venue-persist-plateau-k4 | 20 | 12.3 | 0/20 | 12.3 | 1.4 | 6.4 | 12.3 | surge 20 | delta 20 | 0.0 | - | 0.00 |
| base | venue-persist-plateau-k4-aligned | 20 | 12.5 | 0/20 | 12.5 | 1.5 | 6.5 | 12.5 | surge 19, stagnation 1 | delta 20 | 0.0 | - | 0.00 |
| base | venue-surge-step3 | 20 | 6.0 | 7/20 | 6.5 | 0.5 | 6.0 (3 never) | 6.5 | surge 6, stagnation 5, same cycle 2 | delta 13 | 0.0 | never together 4, not established 3 | 0.00 |
| base | venue-surge-ramp4 | 20 | 13.8 | 0/20 | 12.5 | 4.0 | 13.2 | 12.5 | stagnation 16, surge 2, same cycle 2 | delta 20 | 2.0 | - | 0.00 |
| base | venue-persist-plateau-hist0 | 20 | 11.8 | 0/20 | 11.8 | 1.5 | 6.5 | 11.8 | surge 20 | delta 20 | 0.0 | - | 0.00 |
| poisson-floor | venue-persist-plateau | 20 | 13.2 | 0/20 | 13.0 | 1.5 | 6.5 | 13.0 | surge 19, same cycle 1 | delta 20 | 0.0 | - | 0.00 |
| poisson-floor | venue-persist-plateau-k4 | 20 | 13.5 | 0/20 | 13.4 | 1.4 | 6.4 | 13.4 | surge 20 | delta 20 | 0.0 | - | 0.00 |
| poisson-floor | venue-persist-plateau-k4-aligned | 20 | 13.5 | 0/20 | 13.5 | 1.5 | 6.5 | 13.5 | surge 19, same cycle 1 | delta 20 | 0.0 | - | 0.00 |
| poisson-floor | venue-surge-step3 | 20 | 7.0 | 11/20 | 8.0 (5 never) | 0.5 | 6.0 (3 never) | 8.0 (5 never) | surge 7, same cycle 1, stagnation 1 | delta 9 | 0.0 | no surge 5, not established 3, never together 3 | 0.00 |
| poisson-floor | venue-surge-ramp4 | 20 | 15.0 | 1/20 | 14.0 | 4.0 | 13.2 | 14.0 | surge 8, stagnation 6, same cycle 5 | delta 19 | 2.0 | never together 1 | 0.00 |
| poisson-floor | venue-persist-plateau-hist0 | 20 | 13.8 | 0/20 | 13.5 | 1.5 | 6.5 | 13.5 | surge 18, stagnation 2 | delta 20 | 0.0 | - | 0.00 |
| residual-floor-resolution | venue-persist-plateau | 20 | 15.0 | 0/20 | 15.0 | 1.5 | 6.5 | 15.0 | surge 19, stagnation 1 | delta 20 | 0.0 | - | 0.00 |
| residual-floor-resolution | venue-persist-plateau-k4 | 20 | 14.5 | 0/20 | 14.2 | 1.4 | 6.4 | 14.2 | surge 19, stagnation 1 | delta 20 | 0.0 | - | 0.00 |
| residual-floor-resolution | venue-persist-plateau-k4-aligned | 20 | 15.2 | 0/20 | 15.0 | 1.5 | 6.5 | 15.0 | surge 19, stagnation 1 | delta 20 | 0.0 | - | 0.00 |
| residual-floor-resolution | venue-surge-step3 | 20 | 8.0 | 17/20 | 10.0 (13 never) | 0.5 | 6.0 (3 never) | 10.0 (13 never) | surge 2, same cycle 1 | delta 3 | 0.0 | no surge 13, never together 4 | 0.00 |
| residual-floor-resolution | venue-surge-ramp4 | 20 | 15.2 | 6/20 | 15.0 (2 never) | 4.0 | 13.2 | 15.0 (2 never) | surge 10, stagnation 2, same cycle 2 | delta 14 | 2.0 | never together 4, no surge 2 | 0.00 |
| residual-floor-resolution | venue-persist-plateau-hist0 | 20 | 14.5 | 3/20 | 14.5 (1 never) | 1.5 | 6.5 | 14.5 (1 never) | surge 16, stagnation 1 | delta 17 | 0.0 | never together 2, no surge 1 | 0.00 |
