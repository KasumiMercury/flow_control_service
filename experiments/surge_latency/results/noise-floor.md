# surge latency study: base, poisson-floor, poisson-floor-2se, residual-floor

20 seeds per scenario. Times are minutes from the onset. Delay cells are median [p10-p90] over the runs that fired.

## Summary

| row | base | poisson-floor | poisson-floor-2se | residual-floor |
|---|---|---|---|---|
| standing, 4 h history: delay | 12.2 [10.5-14.0] | 13.2 [12.0-16.0] | 15.0 [12.5-17.5] | 14.0 [12.5-16.5] |
| standing, 15 min history: delay | 12.0 [10.5-13.5] | 13.5 [12.5-16.5] | 14.8 [13.0-16.0] | 14.0 [12.5-16.0] |
| standing, 0 min history: delay | 11.8 [10.5-15.0] | 13.8 [12.0-16.0] | 15.0 [13.0-16.0] | 14.0 [12.0-16.0] |
| standing, onset 5 min after a cold start: delay | 6.5 [6.0-7.0] | 6.5 [6.0-7.0] | 7.0 [6.0-8.5] | 6.5 [6.0-7.0] |
| flow only 4x/15 min, 4 h: delay | 13.8 [11.5-17.0] | 15.0 [12.0-17.0] | 15.2 [13.5-17.5] | 15.0 [12.5-17.0] |
| flow only 4x/15 min, 15 min history: delay | 16.0 [14.0-17.5] | 16.0 [14.0-17.5] | 16.0 [14.5-17.5] | 16.0 [14.0-17.5] |
| flow only 4x/15 min, 15 min history: miss | 10/20 | 10/20 | 11/20 | 10/20 |
| flow only 4x/15 min, 0 min history: delay | 15.5 [12.0-16.0] | 15.5 [13.5-16.0] | 15.5 [14.5-16.0] | 15.5 [14.0-16.0] |
| flow only 4x/15 min, 0 min history: miss | 13/20 | 14/20 | 14/20 | 14/20 |
| flow only 3x step: delay | 6.0 [5.5-7.5] | 7.0 [5.5-11.0] | 7.5 [6.0-7.5] | 7.5 [6.0-8.0] |
| flow only 3x step: miss | 7/20 | 11/20 | 17/20 | 15/20 |
| standing, 2x/15 min: miss | 20/20 | 20/20 | 20/20 | 20/20 |
| standing, 4x/45 min: miss | 20/20 | 20/20 | 20/20 | 20/20 |
| waves with standing: refire min / median | 60.0 / 60.0 | 60.0 / 60.0 | 60.0 / 60.0 | 60.0 / 60.0 |
| plateau with standing: refire min / median | 60.0 / 60.0 | 60.0 / 60.0 | 60.0 / 60.0 | 60.0 / 60.0 |
| plateau with standing: first-fire RI spread | 0.31 (20) | 0.65 (20) | 0.90 (19) | 1.13 (20) |
| venue-persist-plateau: gain over base per seed | median 0.0, min 0.0 (20) | median -1.0, min -3.0 (20) | median -2.5, min -5.5 (19) | median -2.0, min -3.5 (20) |
| venue-persist-plateau-hist15: gain over base per seed | median 0.0, min 0.0 (20) | median -1.5, min -6.0 (20) | median -2.5, min -4.0 (16) | median -2.0, min -4.0 (19) |
| venue-persist-plateau-hist0: gain over base per seed | median 0.0, min 0.0 (20) | median -1.5, min -4.0 (20) | median -3.2, min -6.0 (16) | median -2.0, min -5.5 (19) |
| venue-surge-ramp4: gain over base per seed | median 0.0, min 0.0 (20) | median 0.0, min -4.0 (19) | median -1.8, min -6.5 (14) | median -0.5, min -5.5 (17) |
| false fires: venue-standing-j1j2-steady-low-p10 | 8 | 4 | 2 | 2 |
| false fires: all scenarios | 8 | 4 | 2 | 2 |

## Comparison

| variant | scenario | runs | false fires | delay median [p10-p90] | miss | fires/run | refire min / median | first-fire RI spread (n) | steady edge-cycles: surge skipped / surge / established / both (worst edge) |
|---|---|---|---|---|---|---|---|---|---|
| base | venue-persist-k1-per-report | 20 | 0 | 12.2 [10.5-14.0] | 0/20 | 1.70 | 60.0 / 60.0 | 0.31 (20) | - |
| poisson-floor | venue-persist-k1-per-report | 20 | 0 | 13.2 [12.0-16.0] | 0/20 | 1.70 | 60.0 / 60.0 | 0.65 (20) | - |
| poisson-floor-2se | venue-persist-k1-per-report | 20 | 0 | 15.0 [12.5-17.5] | 1/20 | 1.45 | 60.0 / 60.0 | 0.90 (19) | - |
| residual-floor | venue-persist-k1-per-report | 20 | 0 | 14.0 [12.5-16.5] | 0/20 | 1.75 | 60.0 / 60.0 | 1.13 (20) | - |
| base | venue-persist-plateau | 20 | 0 | 12.2 [10.5-14.0] | 0/20 | 1.80 | 60.0 / 60.0 | 0.31 (20) | - |
| poisson-floor | venue-persist-plateau | 20 | 0 | 13.2 [12.0-16.0] | 0/20 | 1.50 | 60.0 / 60.0 | 0.65 (20) | - |
| poisson-floor-2se | venue-persist-plateau | 20 | 0 | 15.0 [12.5-17.5] | 1/20 | 1.25 | 60.0 / 60.0 | 0.90 (19) | - |
| residual-floor | venue-persist-plateau | 20 | 0 | 14.0 [12.5-16.5] | 0/20 | 1.50 | 60.0 / 60.0 | 1.13 (20) | - |
| base | venue-persist-plateau-cold5 | 20 | 0 | 6.5 [6.0-7.0] | 0/20 | 1.00 | - | 0.27 (20) | - |
| poisson-floor | venue-persist-plateau-cold5 | 20 | 0 | 6.5 [6.0-7.0] | 0/20 | 1.00 | - | 0.24 (20) | - |
| poisson-floor-2se | venue-persist-plateau-cold5 | 20 | 0 | 7.0 [6.0-8.5] | 3/20 | 0.85 | - | 0.09 (17) | - |
| residual-floor | venue-persist-plateau-cold5 | 20 | 0 | 6.5 [6.0-7.0] | 1/20 | 0.95 | - | 0.15 (19) | - |
| base | venue-persist-plateau-hist0 | 20 | 0 | 11.8 [10.5-15.0] | 0/20 | 1.00 | - | 0.12 (20) | - |
| poisson-floor | venue-persist-plateau-hist0 | 20 | 0 | 13.8 [12.0-16.0] | 0/20 | 1.00 | - | 0.66 (20) | - |
| poisson-floor-2se | venue-persist-plateau-hist0 | 20 | 0 | 15.0 [13.0-16.0] | 4/20 | 0.80 | - | 0.76 (16) | - |
| residual-floor | venue-persist-plateau-hist0 | 20 | 0 | 14.0 [12.0-16.0] | 1/20 | 0.95 | - | 0.31 (19) | - |
| base | venue-persist-plateau-hist15 | 20 | 0 | 12.0 [10.5-13.5] | 0/20 | 1.00 | - | 0.16 (20) | - |
| poisson-floor | venue-persist-plateau-hist15 | 20 | 0 | 13.5 [12.5-16.5] | 0/20 | 1.00 | - | 0.33 (20) | - |
| poisson-floor-2se | venue-persist-plateau-hist15 | 20 | 0 | 14.8 [13.0-16.0] | 4/20 | 0.80 | - | 0.30 (16) | - |
| residual-floor | venue-persist-plateau-hist15 | 20 | 0 | 14.0 [12.5-16.0] | 1/20 | 0.95 | - | 0.39 (19) | - |
| base | venue-standing-j1j2-steady-low-p10 | 20 | 8 | - | - | 0.40 | 60.0 / 60.0 | 1.30 (7) | 0 (in_j1 0) / 203 (j1_j2 178) / 858 (j1_j2 858) / 10 (j1_j2 10) of 33740 |
| poisson-floor | venue-standing-j1j2-steady-low-p10 | 20 | 4 | - | - | 0.20 | 60.0 / 60.0 | 0.32 (3) | 0 (in_j1 0) / 53 (j1_j2 53) / 903 (j1_j2 903) / 4 (j1_j2 4) of 33740 |
| poisson-floor-2se | venue-standing-j1j2-steady-low-p10 | 20 | 2 | - | - | 0.10 | - | 1.07 (2) | 0 (in_j1 0) / 12 (j1_j2 12) / 927 (j1_j2 927) / 2 (j1_j2 2) of 33740 |
| residual-floor | venue-standing-j1j2-steady-low-p10 | 20 | 2 | - | - | 0.10 | - | 1.07 (2) | 0 (in_j1 0) / 18 (j1_j2 18) / 917 (j1_j2 917) / 3 (j1_j2 3) of 33740 |
| base | venue-standing-steady-flow | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 746 (j1_hallA 746) / 0 (in_j1 0) of 33740 |
| poisson-floor | venue-standing-steady-flow | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 746 (j1_hallA 746) / 0 (in_j1 0) of 33740 |
| poisson-floor-2se | venue-standing-steady-flow | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 746 (j1_hallA 746) / 0 (in_j1 0) of 33740 |
| residual-floor | venue-standing-steady-flow | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 746 (j1_hallA 746) / 0 (in_j1 0) of 33740 |
| base | venue-standing-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 203 (j1_j2 178) / 859 (j1_hallA 859) / 0 (in_j1 0) of 33740 |
| poisson-floor | venue-standing-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 53 (j1_j2 53) / 859 (j1_hallA 859) / 0 (in_j1 0) of 33740 |
| poisson-floor-2se | venue-standing-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 12 (j1_j2 12) / 859 (j1_hallA 859) / 0 (in_j1 0) of 33740 |
| residual-floor | venue-standing-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 18 (j1_j2 18) / 859 (j1_hallA 859) / 0 (in_j1 0) of 33740 |
| base | venue-steady-bursts | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| poisson-floor | venue-steady-bursts | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| poisson-floor-2se | venue-steady-bursts | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| residual-floor | venue-steady-bursts | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| base | venue-steady-bursts-hist15 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 8 (j1_j2 4) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| poisson-floor | venue-steady-bursts-hist15 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| poisson-floor-2se | venue-steady-bursts-hist15 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| residual-floor | venue-steady-bursts-hist15 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| base | venue-steady-cold | 20 | 0 | - | - | 0.00 | - | - | 142 (j1_j2 22) / 798 (j1_j2 152) / 0 (in_j1 0) / 0 (in_j1 0) of 33600 |
| poisson-floor | venue-steady-cold | 20 | 0 | - | - | 0.00 | - | - | 142 (j1_j2 22) / 129 (j1_j2 38) / 0 (in_j1 0) / 0 (in_j1 0) of 33600 |
| poisson-floor-2se | venue-steady-cold | 20 | 0 | - | - | 0.00 | - | - | 142 (j1_j2 22) / 14 (j1_j2 7) / 0 (in_j1 0) / 0 (in_j1 0) of 33600 |
| residual-floor | venue-steady-cold | 20 | 0 | - | - | 0.00 | - | - | 142 (j1_j2 22) / 224 (j1_j2 57) / 0 (in_j1 0) / 0 (in_j1 0) of 33600 |
| base | venue-steady-dip | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 38 (j1_hallA 19) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| poisson-floor | venue-steady-dip | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 4 (hallA_j2 4) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| poisson-floor-2se | venue-steady-dip | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| residual-floor | venue-steady-dip | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 2 (hallA_j2 2) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| base | venue-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 203 (j1_j2 178) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| poisson-floor | venue-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 53 (j1_j2 53) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| poisson-floor-2se | venue-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 12 (j1_j2 12) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| residual-floor | venue-steady-low-p10 | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 18 (j1_j2 18) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| base | venue-steady-noise | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| poisson-floor | venue-steady-noise | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| poisson-floor-2se | venue-steady-noise | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| residual-floor | venue-steady-noise | 20 | 0 | - | - | 0.00 | - | - | 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) / 0 (in_j1 0) of 33740 |
| base | venue-surge-ramp2-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| poisson-floor | venue-surge-ramp2-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| poisson-floor-2se | venue-surge-ramp2-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| residual-floor | venue-surge-ramp2-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| base | venue-surge-ramp4 | 20 | 0 | 13.8 [11.5-17.0] | 0/20 | 1.00 | - | 2.41 (20) | - |
| poisson-floor | venue-surge-ramp4 | 20 | 0 | 15.0 [12.0-17.0] | 1/20 | 0.95 | - | 1.97 (19) | - |
| poisson-floor-2se | venue-surge-ramp4 | 20 | 0 | 15.2 [13.5-17.5] | 6/20 | 0.70 | - | 1.76 (14) | - |
| residual-floor | venue-surge-ramp4 | 20 | 0 | 15.0 [12.5-17.0] | 3/20 | 0.85 | - | 1.77 (17) | - |
| base | venue-surge-ramp4-hist0 | 20 | 0 | 15.5 [12.0-16.0] | 13/20 | 0.35 | - | 1.64 (7) | - |
| poisson-floor | venue-surge-ramp4-hist0 | 20 | 0 | 15.5 [13.5-16.0] | 14/20 | 0.30 | - | 1.74 (6) | - |
| poisson-floor-2se | venue-surge-ramp4-hist0 | 20 | 0 | 15.5 [14.5-16.0] | 14/20 | 0.30 | - | 1.05 (6) | - |
| residual-floor | venue-surge-ramp4-hist0 | 20 | 0 | 15.5 [14.0-16.0] | 14/20 | 0.30 | - | 1.80 (6) | - |
| base | venue-surge-ramp4-hist15 | 20 | 0 | 16.0 [14.0-17.5] | 10/20 | 0.50 | - | 2.21 (10) | - |
| poisson-floor | venue-surge-ramp4-hist15 | 20 | 0 | 16.0 [14.0-17.5] | 10/20 | 0.50 | - | 2.21 (10) | - |
| poisson-floor-2se | venue-surge-ramp4-hist15 | 20 | 0 | 16.0 [14.5-17.5] | 11/20 | 0.45 | - | 2.30 (9) | - |
| residual-floor | venue-surge-ramp4-hist15 | 20 | 0 | 16.0 [14.0-17.5] | 10/20 | 0.50 | - | 2.21 (10) | - |
| base | venue-surge-slow45-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| poisson-floor | venue-surge-slow45-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| poisson-floor-2se | venue-surge-slow45-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| residual-floor | venue-surge-slow45-standing | 20 | 0 | - | 20/20 | 0.00 | - | - | - |
| base | venue-surge-step3 | 20 | 0 | 6.0 [5.5-7.5] | 7/20 | 0.65 | - | 2.14 (13) | - |
| poisson-floor | venue-surge-step3 | 20 | 0 | 7.0 [5.5-11.0] | 11/20 | 0.45 | - | 1.56 (9) | - |
| poisson-floor-2se | venue-surge-step3 | 20 | 0 | 7.5 [6.0-7.5] | 17/20 | 0.15 | - | 2.05 (3) | - |
| residual-floor | venue-surge-step3 | 20 | 0 | 7.5 [6.0-8.0] | 15/20 | 0.25 | - | 1.73 (5) | - |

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
| poisson-floor | venue-surge-ramp4 | 20 | 15.0 | 1/20 | 14.0 | 4.0 | 13.2 | 14.0 | surge 8, stagnation 6, same cycle 5 | delta 19 | 2.0 | never together 1 | 0.00 |
| poisson-floor | venue-surge-step3 | 20 | 7.0 | 11/20 | 8.0 (5 never) | 0.5 | 6.0 (3 never) | 8.0 (5 never) | surge 7, same cycle 1, stagnation 1 | delta 9 | 0.0 | no surge 5, not established 3, never together 3 | 0.00 |
| poisson-floor | venue-surge-ramp4-hist15 | 20 | 16.0 | 10/20 | 13.5 | 4.2 | 16.0 (8 never) | 13.5 | stagnation 9, same cycle 1 | delta 10 | 3.0 | not established 8, never together 2 | 0.00 |
| poisson-floor | venue-surge-ramp4-hist0 | 20 | 15.5 | 14/20 | 14.0 | 4.0 | 15.5 (13 never) | 14.0 | stagnation 5, surge 1 | delta 6 | 2.0 | not established 13, never together 1 | 0.00 |
| poisson-floor | venue-persist-plateau | 20 | 13.2 | 0/20 | 13.0 | 1.5 | 6.5 | 13.0 | surge 19, same cycle 1 | delta 20 | 0.0 | - | 0.00 |
| poisson-floor | venue-persist-plateau-hist15 | 20 | 13.5 | 0/20 | 13.5 | 1.5 | 6.5 | 13.5 | surge 19, stagnation 1 | delta 20 | 0.0 | - | 0.00 |
| poisson-floor | venue-persist-plateau-hist0 | 20 | 13.8 | 0/20 | 13.5 | 1.5 | 6.5 | 13.5 | surge 18, stagnation 2 | delta 20 | 0.0 | - | 0.00 |
| poisson-floor | venue-persist-plateau-cold5 | 20 | 6.5 | 0/20 | 1.8 | 1.5 | 6.5 | 3.8 | stagnation 14, same cycle 4, surge 2 | delta 20 | 0.0 | - | 0.00 |
| poisson-floor | venue-surge-ramp2-standing | 20 | - | 20/20 | - (20 never) | 1.5 | 6.5 | - (20 never) | - | - | - | no surge 20 | 0.00 |
| poisson-floor | venue-surge-slow45-standing | 20 | - | 20/20 | - (20 never) | 1.5 | 6.5 | - (20 never) | - | - | - | no surge 20 | 0.00 |
| poisson-floor | venue-persist-k1-per-report | 20 | 13.2 | 0/20 | 13.0 | 1.5 | 6.5 | 13.0 | surge 19, same cycle 1 | delta 20 | 0.0 | - | 0.00 |
| poisson-floor-2se | venue-surge-ramp4 | 20 | 15.2 | 6/20 | 15.0 (2 never) | 4.0 | 13.2 | 15.0 (2 never) | surge 9, stagnation 3, same cycle 2 | delta 14 | 2.0 | never together 4, no surge 2 | 0.00 |
| poisson-floor-2se | venue-surge-step3 | 20 | 7.5 | 17/20 | 9.8 (12 never) | 0.5 | 6.0 (3 never) | 9.5 (13 never) | surge 2, same cycle 1 | delta 3 | 0.0 | no surge 12, never together 5 | 0.00 |
| poisson-floor-2se | venue-surge-ramp4-hist15 | 20 | 16.0 | 11/20 | 15.0 (1 never) | 4.2 | 16.0 (8 never) | 15.0 (1 never) | stagnation 6, same cycle 2, surge 1 | delta 9 | 3.0 | not established 7, never together 3, no surge 1 | 0.00 |
| poisson-floor-2se | venue-surge-ramp4-hist0 | 20 | 15.5 | 14/20 | 15.0 (1 never) | 4.0 | 15.5 (13 never) | 15.0 (1 never) | stagnation 5, surge 1 | delta 6 | 2.0 | not established 12, no surge 1, never together 1 | 0.00 |
| poisson-floor-2se | venue-persist-plateau | 20 | 15.0 | 1/20 | 15.0 (1 never) | 1.5 | 6.5 | 15.0 (1 never) | surge 18, stagnation 1 | delta 19 | 0.0 | no surge 1 | 0.00 |
| poisson-floor-2se | venue-persist-plateau-hist15 | 20 | 14.8 | 4/20 | 15.0 (1 never) | 1.5 | 6.5 | 15.0 (1 never) | surge 16 | delta 16 | 0.0 | never together 3, no surge 1 | 0.00 |
| poisson-floor-2se | venue-persist-plateau-hist0 | 20 | 15.0 | 4/20 | 15.0 (1 never) | 1.5 | 6.5 | 15.0 (2 never) | surge 15, stagnation 1 | delta 16 | 0.0 | never together 3, no surge 1 | 0.00 |
| poisson-floor-2se | venue-persist-plateau-cold5 | 20 | 7.0 | 3/20 | 6.0 | 1.5 | 6.5 | 7.0 | surge 11, stagnation 5, same cycle 1 | delta 17 | 0.0 | never together 3 | 0.00 |
| poisson-floor-2se | venue-surge-ramp2-standing | 20 | - | 20/20 | - (20 never) | 1.5 | 6.5 | - (20 never) | - | - | - | no surge 20 | 0.00 |
| poisson-floor-2se | venue-surge-slow45-standing | 20 | - | 20/20 | - (20 never) | 1.5 | 6.5 | - (20 never) | - | - | - | no surge 20 | 0.00 |
| poisson-floor-2se | venue-persist-k1-per-report | 20 | 15.0 | 1/20 | 15.0 (1 never) | 1.5 | 6.5 | 15.0 (1 never) | surge 18, stagnation 1 | delta 19 | 0.0 | no surge 1 | 0.00 |
| residual-floor | venue-surge-ramp4 | 20 | 15.0 | 3/20 | 14.0 | 4.0 | 13.2 | 14.0 | surge 9, stagnation 6, same cycle 2 | delta 17 | 1.0 | never together 3 | 0.00 |
| residual-floor | venue-surge-step3 | 20 | 7.5 | 15/20 | 8.5 (8 never) | 0.5 | 6.0 (3 never) | 8.5 (8 never) | surge 4, stagnation 1 | delta 5 | 0.0 | no surge 8, never together 6, not established 1 | 0.00 |
| residual-floor | venue-surge-ramp4-hist15 | 20 | 16.0 | 10/20 | 14.5 (1 never) | 4.2 | 16.0 (8 never) | 14.5 (1 never) | stagnation 8, same cycle 2 | delta 10 | 3.0 | not established 7, never together 2, no surge 1 | 0.00 |
| residual-floor | venue-surge-ramp4-hist0 | 20 | 15.5 | 14/20 | 14.0 | 4.0 | 15.5 (13 never) | 14.0 (1 never) | stagnation 5, surge 1 | delta 6 | 2.0 | not established 13, never together 1 | 0.00 |
| residual-floor | venue-persist-plateau | 20 | 14.0 | 0/20 | 13.8 | 1.5 | 6.5 | 13.8 | surge 19, stagnation 1 | delta 20 | 0.0 | - | 0.00 |
| residual-floor | venue-persist-plateau-hist15 | 20 | 14.0 | 1/20 | 14.2 | 1.5 | 6.5 | 14.2 | surge 19 | delta 19 | 0.0 | never together 1 | 0.00 |
| residual-floor | venue-persist-plateau-hist0 | 20 | 14.0 | 1/20 | 14.0 (1 never) | 1.5 | 6.5 | 14.0 (1 never) | surge 18, same cycle 1 | delta 19 | 0.0 | no surge 1 | 0.00 |
| residual-floor | venue-persist-plateau-cold5 | 20 | 6.5 | 1/20 | 2.5 | 1.5 | 6.5 | 4.0 | stagnation 12, same cycle 5, surge 2 | delta 19 | 0.0 | never together 1 | 0.00 |
| residual-floor | venue-surge-ramp2-standing | 20 | - | 20/20 | - (20 never) | 1.5 | 6.5 | - (20 never) | - | - | - | no surge 20 | 0.00 |
| residual-floor | venue-surge-slow45-standing | 20 | - | 20/20 | - (20 never) | 1.5 | 6.5 | - (20 never) | - | - | - | no surge 20 | 0.00 |
| residual-floor | venue-persist-k1-per-report | 20 | 14.0 | 0/20 | 13.8 | 1.5 | 6.5 | 13.8 | surge 19, stagnation 1 | delta 20 | 0.0 | - | 0.00 |
