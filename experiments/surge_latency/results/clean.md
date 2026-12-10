# surge latency study: base, surge-recent, hold-pause, surge-recent+hold-pause, segments

1 seeds per scenario, no noise. Times are minutes from the onset. Delay cells are median [p10-p90] over the runs that fired.

## Summary

| row | base | surge-recent | hold-pause | surge-recent+hold-pause | segments |
|---|---|---|---|---|---|
| standing, 4 h history: delay | 13.0 [13.0-13.0] | 9.0 [9.0-9.0] | 13.0 [13.0-13.0] | 9.0 [9.0-9.0] | 9.0 [9.0-9.0] |
| standing, 15 min history: delay | 13.0 [13.0-13.0] | 9.0 [9.0-9.0] | 13.0 [13.0-13.0] | 9.0 [9.0-9.0] | 9.0 [9.0-9.0] |
| standing, 0 min history: delay | 13.0 [13.0-13.0] | 8.0 [8.0-8.0] | 13.0 [13.0-13.0] | 8.0 [8.0-8.0] | 8.0 [8.0-8.0] |
| standing, onset 5 min after a cold start: delay | 6.5 [6.5-6.5] | 6.5 [6.5-6.5] | 6.5 [6.5-6.5] | 6.5 [6.5-6.5] | 4.0 [4.0-4.0] |
| flow only 4x/15 min, 4 h: delay | 13.0 [13.0-13.0] | 11.5 [11.5-11.5] | 13.0 [13.0-13.0] | 11.5 [11.5-11.5] | 9.0 [9.0-9.0] |
| flow only 4x/15 min, 15 min history: delay | 13.0 [13.0-13.0] | 12.5 [12.5-12.5] | 13.0 [13.0-13.0] | 12.5 [12.5-12.5] | 9.0 [9.0-9.0] |
| flow only 4x/15 min, 15 min history: miss | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 |
| flow only 4x/15 min, 0 min history: delay | 13.0 [13.0-13.0] | 12.5 [12.5-12.5] | 13.0 [13.0-13.0] | 12.5 [12.5-12.5] | 9.0 [9.0-9.0] |
| flow only 4x/15 min, 0 min history: miss | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 |
| flow only 3x step: delay | 7.5 [7.5-7.5] | 6.0 [6.0-6.0] | 7.5 [7.5-7.5] | 6.0 [6.0-6.0] | 3.0 [3.0-3.0] |
| flow only 3x step: miss | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 |
| standing, 2x/15 min: miss | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| standing, 4x/45 min: miss | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| waves with standing: refire min / median | - | - | - | - | 3.0 / 3.5 |
| plateau with standing: refire min / median | 60.0 / 60.0 | 60.0 / 60.0 | 60.0 / 60.0 | 60.0 / 60.0 | 3.0 / 3.5 |
| plateau with standing: first-fire RI spread | - | - | - | - | - |
| venue-persist-plateau: gain over base per seed | median 0.0, min 0.0 (1) | median 4.0, min 4.0 (1) | median 0.0, min 0.0 (1) | median 4.0, min 4.0 (1) | median 4.0, min 4.0 (1) |
| venue-persist-plateau-hist15: gain over base per seed | median 0.0, min 0.0 (1) | median 4.0, min 4.0 (1) | median 0.0, min 0.0 (1) | median 4.0, min 4.0 (1) | median 4.0, min 4.0 (1) |
| venue-persist-plateau-hist0: gain over base per seed | median 0.0, min 0.0 (1) | median 5.0, min 5.0 (1) | median 0.0, min 0.0 (1) | median 5.0, min 5.0 (1) | median 5.0, min 5.0 (1) |
| venue-surge-ramp4: gain over base per seed | median 0.0, min 0.0 (1) | median 1.5, min 1.5 (1) | median 0.0, min 0.0 (1) | median 1.5, min 1.5 (1) | median 4.0, min 4.0 (1) |
| false fires: all scenarios | 0 | 0 | 0 | 0 | 0 |

## Comparison

| variant | scenario | runs | false fires | delay median [p10-p90] | miss | fires/run | refire min / median | first-fire RI spread (n) | steady edge-cycles: surge skipped / surge / established / both (worst edge) |
|---|---|---|---|---|---|---|---|---|---|
| base | venue-persist-k1-per-report | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| hold-pause | venue-persist-k1-per-report | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| segments | venue-persist-k1-per-report | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 4.00 | 3.0 / 3.5 | - | - |
| surge-recent | venue-persist-k1-per-report | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 1.00 | - | - | - |
| surge-recent+hold-pause | venue-persist-k1-per-report | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 1.00 | - | - | - |
| base | venue-persist-plateau | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 2.00 | 60.0 / 60.0 | - | - |
| hold-pause | venue-persist-plateau | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 2.00 | 60.0 / 60.0 | - | - |
| segments | venue-persist-plateau | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 4.00 | 3.0 / 3.5 | - | - |
| surge-recent | venue-persist-plateau | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 2.00 | 60.0 / 60.0 | - | - |
| surge-recent+hold-pause | venue-persist-plateau | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 2.00 | 60.0 / 60.0 | - | - |
| base | venue-persist-plateau-cold5 | 1 | 0 | 6.5 [6.5-6.5] | 0/1 | 1.00 | - | - | - |
| hold-pause | venue-persist-plateau-cold5 | 1 | 0 | 6.5 [6.5-6.5] | 0/1 | 1.00 | - | - | - |
| segments | venue-persist-plateau-cold5 | 1 | 0 | 4.0 [4.0-4.0] | 0/1 | 2.00 | 12.5 / 12.5 | - | - |
| surge-recent | venue-persist-plateau-cold5 | 1 | 0 | 6.5 [6.5-6.5] | 0/1 | 1.00 | - | - | - |
| surge-recent+hold-pause | venue-persist-plateau-cold5 | 1 | 0 | 6.5 [6.5-6.5] | 0/1 | 1.00 | - | - | - |
| base | venue-persist-plateau-hist0 | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| hold-pause | venue-persist-plateau-hist0 | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| segments | venue-persist-plateau-hist0 | 1 | 0 | 8.0 [8.0-8.0] | 0/1 | 2.00 | 9.5 / 9.5 | - | - |
| surge-recent | venue-persist-plateau-hist0 | 1 | 0 | 8.0 [8.0-8.0] | 0/1 | 1.00 | - | - | - |
| surge-recent+hold-pause | venue-persist-plateau-hist0 | 1 | 0 | 8.0 [8.0-8.0] | 0/1 | 1.00 | - | - | - |
| base | venue-persist-plateau-hist15 | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| hold-pause | venue-persist-plateau-hist15 | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| segments | venue-persist-plateau-hist15 | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 1.00 | - | - | - |
| surge-recent | venue-persist-plateau-hist15 | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 1.00 | - | - | - |
| surge-recent+hold-pause | venue-persist-plateau-hist15 | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 1.00 | - | - | - |
| base | venue-surge-ramp2-standing | 1 | 0 | - | 1/1 | 0.00 | - | - | - |
| hold-pause | venue-surge-ramp2-standing | 1 | 0 | - | 1/1 | 0.00 | - | - | - |
| segments | venue-surge-ramp2-standing | 1 | 0 | - | 1/1 | 0.00 | - | - | - |
| surge-recent | venue-surge-ramp2-standing | 1 | 0 | - | 1/1 | 0.00 | - | - | - |
| surge-recent+hold-pause | venue-surge-ramp2-standing | 1 | 0 | - | 1/1 | 0.00 | - | - | - |
| base | venue-surge-ramp4 | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| hold-pause | venue-surge-ramp4 | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| segments | venue-surge-ramp4 | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 2.00 | 7.0 / 7.0 | - | - |
| surge-recent | venue-surge-ramp4 | 1 | 0 | 11.5 [11.5-11.5] | 0/1 | 1.00 | - | - | - |
| surge-recent+hold-pause | venue-surge-ramp4 | 1 | 0 | 11.5 [11.5-11.5] | 0/1 | 1.00 | - | - | - |
| base | venue-surge-ramp4-hist0 | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| hold-pause | venue-surge-ramp4-hist0 | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| segments | venue-surge-ramp4-hist0 | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 1.00 | - | - | - |
| surge-recent | venue-surge-ramp4-hist0 | 1 | 0 | 12.5 [12.5-12.5] | 0/1 | 1.00 | - | - | - |
| surge-recent+hold-pause | venue-surge-ramp4-hist0 | 1 | 0 | 12.5 [12.5-12.5] | 0/1 | 1.00 | - | - | - |
| base | venue-surge-ramp4-hist15 | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| hold-pause | venue-surge-ramp4-hist15 | 1 | 0 | 13.0 [13.0-13.0] | 0/1 | 1.00 | - | - | - |
| segments | venue-surge-ramp4-hist15 | 1 | 0 | 9.0 [9.0-9.0] | 0/1 | 1.00 | - | - | - |
| surge-recent | venue-surge-ramp4-hist15 | 1 | 0 | 12.5 [12.5-12.5] | 0/1 | 1.00 | - | - | - |
| surge-recent+hold-pause | venue-surge-ramp4-hist15 | 1 | 0 | 12.5 [12.5-12.5] | 0/1 | 1.00 | - | - | - |
| base | venue-surge-slow45-standing | 1 | 0 | - | 1/1 | 0.00 | - | - | - |
| hold-pause | venue-surge-slow45-standing | 1 | 0 | - | 1/1 | 0.00 | - | - | - |
| segments | venue-surge-slow45-standing | 1 | 0 | - | 1/1 | 0.00 | - | - | - |
| surge-recent | venue-surge-slow45-standing | 1 | 0 | - | 1/1 | 0.00 | - | - | - |
| surge-recent+hold-pause | venue-surge-slow45-standing | 1 | 0 | - | 1/1 | 0.00 | - | - | - |
| base | venue-surge-step3 | 1 | 0 | 7.5 [7.5-7.5] | 0/1 | 1.00 | - | - | - |
| hold-pause | venue-surge-step3 | 1 | 0 | 7.5 [7.5-7.5] | 0/1 | 1.00 | - | - | - |
| segments | venue-surge-step3 | 1 | 0 | 3.0 [3.0-3.0] | 0/1 | 2.00 | 7.0 / 7.0 | - | - |
| surge-recent | venue-surge-step3 | 1 | 0 | 6.0 [6.0-6.0] | 0/1 | 1.00 | - | - | - |
| surge-recent+hold-pause | venue-surge-step3 | 1 | 0 | 6.0 [6.0-6.0] | 0/1 | 1.00 | - | - | - |

## Attribution

| variant | scenario | runs | fire (median) | miss | surge first on | (a) first on | (a) established first | (a) and surge first together | last true at fire | (a) last part | (a) restarts before the run that fired (median) | miss reasons | skipped share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base | venue-surge-ramp4 | 1 | 13.0 | 0/1 | 13.0 | 6.5 | 11.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| base | venue-surge-step3 | 1 | 7.5 | 0/1 | 7.5 | 1.0 | 6.0 | 7.5 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| base | venue-surge-ramp4-hist15 | 1 | 13.0 | 0/1 | 13.0 | 7.5 | 12.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| base | venue-surge-ramp4-hist0 | 1 | 13.0 | 0/1 | 13.0 | 7.5 | 12.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| base | venue-persist-plateau | 1 | 13.0 | 0/1 | 13.0 | 1.5 | 6.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| base | venue-persist-plateau-hist15 | 1 | 13.0 | 0/1 | 13.0 | 1.5 | 6.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| base | venue-persist-plateau-hist0 | 1 | 13.0 | 0/1 | 13.0 | 1.5 | 6.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| base | venue-persist-plateau-cold5 | 1 | 6.5 | 0/1 | 3.0 | 1.5 | 6.5 | 3.0 | stagnation 1 | delta 1 | 0.0 | - | 0.00 |
| base | venue-surge-ramp2-standing | 1 | - | 1/1 | - (1 never) | 1.5 | 6.5 | - (1 never) | - | - | - | no surge 1 | 0.00 |
| base | venue-surge-slow45-standing | 1 | - | 1/1 | - (1 never) | 1.5 | 6.5 | - (1 never) | - | - | - | no surge 1 | 0.00 |
| base | venue-persist-k1-per-report | 1 | 13.0 | 0/1 | 13.0 | 1.5 | 6.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent | venue-surge-ramp4 | 1 | 11.5 | 0/1 | 9.0 | 6.5 | 11.5 | 9.0 | stagnation 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent | venue-surge-step3 | 1 | 6.0 | 0/1 | 3.0 | 1.0 | 6.0 | 3.0 | stagnation 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent | venue-surge-ramp4-hist15 | 1 | 12.5 | 0/1 | 9.0 | 7.5 | 12.5 | 9.0 | stagnation 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent | venue-surge-ramp4-hist0 | 1 | 12.5 | 0/1 | 9.0 | 7.5 | 12.5 | 9.0 | stagnation 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent | venue-persist-plateau | 1 | 9.0 | 0/1 | 9.0 | 1.5 | 6.5 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent | venue-persist-plateau-hist15 | 1 | 9.0 | 0/1 | 9.0 | 1.5 | 6.5 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent | venue-persist-plateau-hist0 | 1 | 8.0 | 0/1 | 8.0 | 1.5 | 6.5 | 8.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent | venue-persist-plateau-cold5 | 1 | 6.5 | 0/1 | 4.0 | 1.5 | 6.5 | 4.0 | stagnation 1 | delta 1 | 0.0 | - | 0.01 |
| surge-recent | venue-surge-ramp2-standing | 1 | - | 1/1 | - (1 never) | 1.5 | 6.5 | - (1 never) | - | - | - | no surge 1 | 0.00 |
| surge-recent | venue-surge-slow45-standing | 1 | - | 1/1 | - (1 never) | 1.5 | 6.5 | - (1 never) | - | - | - | no surge 1 | 0.00 |
| surge-recent | venue-persist-k1-per-report | 1 | 9.0 | 0/1 | 9.0 | 1.5 | 6.5 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| hold-pause | venue-surge-ramp4 | 1 | 13.0 | 0/1 | 13.0 | 6.5 | 11.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| hold-pause | venue-surge-step3 | 1 | 7.5 | 0/1 | 7.5 | 1.0 | 6.0 | 7.5 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| hold-pause | venue-surge-ramp4-hist15 | 1 | 13.0 | 0/1 | 13.0 | 7.5 | 12.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| hold-pause | venue-surge-ramp4-hist0 | 1 | 13.0 | 0/1 | 13.0 | 7.5 | 12.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| hold-pause | venue-persist-plateau | 1 | 13.0 | 0/1 | 13.0 | 1.5 | 6.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| hold-pause | venue-persist-plateau-hist15 | 1 | 13.0 | 0/1 | 13.0 | 1.5 | 6.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| hold-pause | venue-persist-plateau-hist0 | 1 | 13.0 | 0/1 | 13.0 | 1.5 | 6.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| hold-pause | venue-persist-plateau-cold5 | 1 | 6.5 | 0/1 | 3.0 | 1.5 | 6.5 | 3.0 | stagnation 1 | delta 1 | 0.0 | - | 0.00 |
| hold-pause | venue-surge-ramp2-standing | 1 | - | 1/1 | - (1 never) | 1.5 | 6.5 | - (1 never) | - | - | - | no surge 1 | 0.00 |
| hold-pause | venue-surge-slow45-standing | 1 | - | 1/1 | - (1 never) | 1.5 | 6.5 | - (1 never) | - | - | - | no surge 1 | 0.00 |
| hold-pause | venue-persist-k1-per-report | 1 | 13.0 | 0/1 | 13.0 | 1.5 | 6.5 | 13.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-surge-ramp4 | 1 | 11.5 | 0/1 | 9.0 | 6.5 | 11.5 | 9.0 | stagnation 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-surge-step3 | 1 | 6.0 | 0/1 | 3.0 | 1.0 | 6.0 | 3.0 | stagnation 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-surge-ramp4-hist15 | 1 | 12.5 | 0/1 | 9.0 | 7.5 | 12.5 | 9.0 | stagnation 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-surge-ramp4-hist0 | 1 | 12.5 | 0/1 | 9.0 | 7.5 | 12.5 | 9.0 | stagnation 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-persist-plateau | 1 | 9.0 | 0/1 | 9.0 | 1.5 | 6.5 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-persist-plateau-hist15 | 1 | 9.0 | 0/1 | 9.0 | 1.5 | 6.5 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-persist-plateau-hist0 | 1 | 8.0 | 0/1 | 8.0 | 1.5 | 6.5 | 8.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| surge-recent+hold-pause | venue-persist-plateau-cold5 | 1 | 6.5 | 0/1 | 4.0 | 1.5 | 6.5 | 4.0 | stagnation 1 | delta 1 | 0.0 | - | 0.01 |
| surge-recent+hold-pause | venue-surge-ramp2-standing | 1 | - | 1/1 | - (1 never) | 1.5 | 6.5 | - (1 never) | - | - | - | no surge 1 | 0.00 |
| surge-recent+hold-pause | venue-surge-slow45-standing | 1 | - | 1/1 | - (1 never) | 1.5 | 6.5 | - (1 never) | - | - | - | no surge 1 | 0.00 |
| surge-recent+hold-pause | venue-persist-k1-per-report | 1 | 9.0 | 0/1 | 9.0 | 1.5 | 6.5 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| segments | venue-surge-ramp4 | 1 | 9.0 | 0/1 | 9.0 | 8.0 | 8.0 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| segments | venue-surge-step3 | 1 | 3.0 | 0/1 | 3.0 | 3.0 | 3.0 | 3.0 | same cycle 1 | delta 1 | 0.0 | - | 0.00 |
| segments | venue-surge-ramp4-hist15 | 1 | 9.0 | 0/1 | 9.0 | 8.5 | 8.5 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| segments | venue-surge-ramp4-hist0 | 1 | 9.0 | 0/1 | 9.0 | 8.5 | 8.5 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| segments | venue-persist-plateau | 1 | 9.0 | 0/1 | 9.0 | 3.0 | 3.0 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| segments | venue-persist-plateau-hist15 | 1 | 9.0 | 0/1 | 9.0 | 3.0 | 3.0 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| segments | venue-persist-plateau-hist0 | 1 | 8.0 | 0/1 | 8.0 | 3.0 | 3.0 | 8.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
| segments | venue-persist-plateau-cold5 | 1 | 4.0 | 0/1 | 4.0 | 3.0 | 3.0 | 4.0 | surge 1 | delta 1 | 0.0 | - | 0.01 |
| segments | venue-surge-ramp2-standing | 1 | - | 1/1 | - (1 never) | 3.5 | 3.5 | - (1 never) | - | - | - | no surge 1 | 0.00 |
| segments | venue-surge-slow45-standing | 1 | - | 1/1 | - (1 never) | 3.5 | 3.5 | - (1 never) | - | - | - | no surge 1 | 0.00 |
| segments | venue-persist-k1-per-report | 1 | 9.0 | 0/1 | 9.0 | 3.0 | 3.0 | 9.0 | surge 1 | delta 1 | 0.0 | - | 0.00 |
