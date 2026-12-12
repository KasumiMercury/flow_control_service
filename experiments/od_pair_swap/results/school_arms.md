# school_arms

## OD

| scenario | arm | od_total | truth_in | set_change | swap | docc | swap/od_total | top swapped pairs |
|---|---|---|---|---|---|---|---|---|
| school-steady-noise | anchor_f6 | 0.231 | 40.000 | 0.980 | 0.254 | 0.381 | 1.102 | entrance>elevator_hall_f2 0.02, entrance>elevator_hall_f1 0.02, entrance>elevator_hall_f6 0.02 |
| school-steady-noise | docc_exact | 0.946 | 40.000 | 0.390 | 1.362 | 0.000 | 1.439 | entrance>floor6_goal 1.36 |
| school-spread-k1-per-report | anchor_f6 | 0.337 | 125.623 | 0.918 | 0.163 | 0.383 | 0.484 | elevator_hall_f5>entrance 0.01, elevator_hall_f4>entrance 0.01, elevator_hall_f3>entrance 0.01 |
| school-spread-k1-per-report | docc_exact | 3.698 | 125.623 | 0.384 | 2.446 | 0.000 | 0.661 | entrance>floor6_goal 2.45 |
| school-relay-k1-per-report | anchor_f6 | 0.354 | 14430.135 | 0.900 | 0.148 | 0.381 | 0.418 | elevator_hall_f2>entrance 0.01, elevator_hall_f3>entrance 0.01, entrance>elevator_hall_f5 0.01 |
| school-relay-k1-per-report | docc_exact | 290.884 | 14430.135 | 0.282 | 33.266 | 0.000 | 0.114 | entrance>floor6_goal 33.27 |
| school-simultaneous-spread-k1-per-report | anchor_f6 | 0.266 | 106.241 | 0.966 | 0.216 | 0.383 | 0.809 | entrance>elevator_hall_f2 0.02, entrance>elevator_hall_f5 0.02, entrance>elevator_hall_f1 0.02 |
| school-simultaneous-spread-k1-per-report | docc_exact | 0.393 | 106.241 | 0.165 | 0.570 | 0.000 | 1.449 | entrance>floor6_goal 0.57 |

## probe

| scenario | arm | calls | with_swap | swap | swap/od_total | revert_l1 | nudge_l1 | revert_changed | nudge_changed |
|---|---|---|---|---|---|---|---|---|---|
| school-steady-noise | anchor_f6 | 300.000 | 0.977 | 0.245 | 1.091 | 0.043 | 0.000 | 0.000 | 0.000 |
| school-steady-noise | docc_exact | 300.000 | 0.390 | 1.387 | 1.359 | 0.508 | 0.000 | 0.000 | 0.000 |

## fire

| scenario | arm | calls | with_swap | swap | swap/od_total | revert_l1 | nudge_l1 | revert_changed | nudge_changed |
|---|---|---|---|---|---|---|---|---|---|
| school-spread-k1-per-report | anchor_f6 | 19.000 | 1.000 | 0.167 | 0.498 | 0.010 | 0.000 | 0.000 | 0.000 |
| school-spread-k1-per-report | docc_exact | 19.000 | 0.211 | 0.842 | 0.182 | 0.129 | 0.000 | 0.000 | 0.000 |
| school-relay-k1-per-report | anchor_f6 | 23.000 | 0.870 | 0.123 | 0.306 | 0.009 | 0.000 | 0.000 | 0.000 |
| school-relay-k1-per-report | docc_exact | 23.000 | 0.304 | 36.696 | 0.287 | 1.364 | 0.000 | 2.000 | 0.000 |
| school-simultaneous-spread-k1-per-report | anchor_f6 | 15.000 | 0.933 | 0.173 | 0.692 | 0.010 | 0.000 | 0.000 | 0.000 |
| school-simultaneous-spread-k1-per-report | docc_exact | 15.000 | 0.200 | 0.800 | 2.000 | 0.134 | 0.000 | 0.000 | 0.000 |

## revert_changed calls

- school-relay-k1-per-report docc_exact seed 1 fire t=168.5 toggled={'entrance>floor6_goal': 474.0} proposal=[[[], [], ['e_vertical_elevator_f1_2', 'e_vertical_elevator_f2_3', 'e_vertical_elevator_f3_4', 'e_vertical_elevator_f4_5', 'e_vertical_elevator_f5_6']]] reverted=[[[], [], []]]
- school-relay-k1-per-report docc_exact seed 4 fire t=168.5 toggled={'entrance>floor6_goal': 334.0} proposal=[[[], [], ['e_vertical_elevator_f1_2', 'e_vertical_elevator_f2_3', 'e_vertical_elevator_f3_4', 'e_vertical_elevator_f4_5', 'e_vertical_elevator_f5_6']]] reverted=[[[], [], []]]

## jitter

| scenario | arm | probe_ri_l1 | probe_vs_oracle | probe_oracle_ri_l1 | fire_ri_l1 | fire_oracle_ri_l1 | fire_proposal_changes |
|---|---|---|---|---|---|---|---|
| school-steady-noise | anchor_f6 | 0.052 | - | 0.267 | - | - | - |
| school-steady-noise | docc_exact | 0.491 | - | 0.267 | - | - | - |
| school-spread-k1-per-report | anchor_f6 | - | - | - | 8.885 | 2.426 | 0.000 |
| school-spread-k1-per-report | docc_exact | - | - | - | 8.839 | 2.426 | 0.000 |
| school-relay-k1-per-report | anchor_f6 | - | - | - | 7.134 | 1.125 | 0.000 |
| school-relay-k1-per-report | docc_exact | - | - | - | 9.305 | 1.125 | 0.333 |
| school-simultaneous-spread-k1-per-report | anchor_f6 | - | - | - | 7.611 | 6.147 | 0.000 |
| school-simultaneous-spread-k1-per-report | docc_exact | - | - | - | 7.607 | 6.147 | 0.000 |
