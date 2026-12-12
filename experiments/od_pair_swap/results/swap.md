# swap

## OD

| scenario | arm | od_total | truth_in | set_change | swap | docc | swap/od_total | top swapped pairs |
|---|---|---|---|---|---|---|---|---|
| venue-steady-noise | base | 23.722 | 0.000 | 0.372 | 0.107 | 0.242 | 0.005 | in>hallA 0.04, hallA>out 0.03, in>hallB 0.02 |
| venue-steady-dwell | base | 29.646 | 12.000 | 0.245 | 0.075 | 0.242 | 0.003 | hallA>out 0.03, in>hallA 0.03, in>hallB 0.01 |
| school-steady-noise | base | 1.144 | 40.000 | 0.988 | 1.614 | 0.381 | 1.411 | entrance>floor6_goal 1.33, elevator_hall_f3>entrance 0.02, elevator_hall_f5>entrance 0.02 |
| venue-persist-k1-per-report | base | 47.357 | 0.000 | 0.098 | 0.030 | 0.240 | 0.001 | in>hallA 0.01, hallA>out 0.01, in>hallB 0.00 |
| venue-persist-plateau | base | 53.176 | 0.000 | 0.069 | 0.021 | 0.240 | 0.000 | in>hallA 0.01, hallA>out 0.01, in>hallB 0.00 |
| venue-surge-ramp4 | base | 45.316 | 0.000 | 0.132 | 0.041 | 0.243 | 0.001 | in>hallA 0.02, hallA>out 0.01, in>hallB 0.01 |
| venue-worsen-with-diversity-k1-per-report | base | 111.271 | 0.000 | 0.063 | 0.018 | 0.240 | 0.000 | in>hallA 0.01, hallA>out 0.00, in>hallB 0.00 |
| school-spread-k1-per-report | base | 3.905 | 125.623 | 0.914 | 2.635 | 0.383 | 0.675 | entrance>floor6_goal 2.42, elevator_hall_f1>entrance 0.02, elevator_hall_f4>entrance 0.02 |
| school-relay-k1-per-report | base | 290.953 | 14430.135 | 0.524 | 33.401 | 0.381 | 0.115 | entrance>floor6_goal 33.25, elevator_hall_f4>entrance 0.01, entrance>elevator_hall_f5 0.01 |
| school-simultaneous-spread-k1-per-report | base | 0.644 | 106.241 | 0.970 | 0.784 | 0.383 | 1.216 | entrance>floor6_goal 0.56, entrance>elevator_hall_f2 0.02, entrance>elevator_hall_f4 0.02 |
| ring-transfer | base | 2.211 | 21.326 | 0.404 | 1.465 | 2.885 | 0.663 | n2>n0 0.25, n5>n3 0.24, n5>n0 0.23 |

## probe

| scenario | arm | calls | with_swap | swap | swap/od_total | revert_l1 | nudge_l1 | revert_changed | nudge_changed |
|---|---|---|---|---|---|---|---|---|---|
| venue-steady-noise | base | 306.000 | 0.386 | 0.109 | 0.005 | 0.007 | 0.000 | 2.000 | 0.000 |
| venue-steady-dwell | base | 300.000 | 0.237 | 0.075 | 0.003 | 0.004 | 0.001 | 2.000 | 0.000 |
| school-steady-noise | base | 300.000 | 0.993 | 1.620 | 1.345 | 0.533 | 0.000 | 0.000 | 0.000 |
| ring-transfer | base | 200.000 | 0.605 | 2.284 | 1.520 | 0.523 | 0.000 | 20.000 | 0.000 |

## fire

| scenario | arm | calls | with_swap | swap | swap/od_total | revert_l1 | nudge_l1 | revert_changed | nudge_changed |
|---|---|---|---|---|---|---|---|---|---|
| venue-persist-k1-per-report | base | 7.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.002 | 0.000 | 0.000 |
| venue-persist-plateau | base | 8.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.002 | 0.000 | 0.000 |
| venue-surge-ramp4 | base | 5.000 | 0.200 | 0.068 | 0.001 | 0.006 | 0.001 | 0.000 | 0.000 |
| venue-worsen-with-diversity-k1-per-report | base | 10.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.001 | 0.000 | 0.000 |
| school-spread-k1-per-report | base | 19.000 | 0.947 | 1.031 | 0.212 | 0.135 | 0.000 | 0.000 | 0.000 |
| school-relay-k1-per-report | base | 23.000 | 0.652 | 36.875 | 0.288 | 1.358 | 0.000 | 2.000 | 0.000 |
| school-simultaneous-spread-k1-per-report | base | 15.000 | 0.933 | 0.970 | 1.519 | 0.137 | 0.000 | 0.000 | 0.000 |

## revert_changed calls

- venue-steady-noise base seed 2 probe t=33.5 toggled={'in>hallB': 0.41, 'in>hallA': 0.61} proposal=[[[], [['e_j1_hallA', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- venue-steady-noise base seed 2 probe t=55.5 toggled={'in>hallA': 0.26} proposal=[[[], [['e_j1_hallA', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- venue-steady-dwell base seed 0 probe t=55.0 toggled={'in>hallA': 0.38, 'hallB>out': 0.17} proposal=[[[], [['e_j1_hallA', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- venue-steady-dwell base seed 0 probe t=55.5 toggled={'in>hallA': -0.38, 'hallB>out': -0.17} proposal=[[[], [], []]] reverted=[[[], [['e_j1_hallA', 'CONVERT_ONEWAY']], []]]
- school-relay-k1-per-report base seed 1 fire t=168.5 toggled={'entrance>floor6_goal': 474.0, 'elevator_hall_f1>entrance': -0.16, 'elevator_hall_f4>entrance': -0.1, 'entrance>elevator_hall_f3': -0.09, 'elevator_hall_f6>entrance': -0.09, 'elevator_hall_f5>entrance': -0.13} proposal=[[[], [], ['e_vertical_elevator_f1_2', 'e_vertical_elevator_f2_3', 'e_vertical_elevator_f3_4', 'e_vertical_elevator_f4_5', 'e_vertical_elevator_f5_6']]] reverted=[[[], [], []]]
- school-relay-k1-per-report base seed 4 fire t=168.5 toggled={'entrance>floor6_goal': 334.0, 'entrance>elevator_hall_f6': -0.07, 'entrance>elevator_hall_f2': -0.07, 'elevator_hall_f5>entrance': -0.11, 'entrance>elevator_hall_f4': -0.13, 'elevator_hall_f1>entrance': -0.04, 'elevator_hall_f3>entrance': -0.02} proposal=[[[], [], ['e_vertical_elevator_f1_2', 'e_vertical_elevator_f2_3', 'e_vertical_elevator_f3_4', 'e_vertical_elevator_f4_5', 'e_vertical_elevator_f5_6']]] reverted=[[[], [], []]]
- ring-transfer base seed 0 probe t=14.5 toggled={'n1>n3': -0.94, 'n1>n0': -0.91} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 0 probe t=20.0 toggled={'n1>n3': 1.09, 'n1>n0': 0.91, 'n3>n0': -0.09} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 0 probe t=20.5 toggled={'n0>n3': 0.02, 'n1>n3': -1.09, 'n1>n0': -0.91} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 0 probe t=22.0 toggled={'n4>n0': 1.25, 'n4>n3': 0.75, 'n1>n3': 0.77, 'n1>n0': 1.23, 'n5>n0': -0.01} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 1 probe t=14.5 toggled={'n0>n3': 0.01, 'n1>n3': -0.8, 'n2>n3': -1.59, 'n1>n0': -1.2, 'n2>n0': -2.4} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 1 probe t=24.5 toggled={'n0>n3': 0.38, 'n3>n0': -0.05} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 1 probe t=28.5 toggled={'n3>n0': 0.04, 'n1>n3': -0.62, 'n1>n0': -1.29} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 2 probe t=11.5 toggled={'n5>n3': -3.86, 'n5>n0': -3.06} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 2 probe t=12.0 toggled={'n0>n3': 0.02, 'n2>n3': -1.38, 'n2>n0': -2.19} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 2 probe t=13.0 toggled={'n0>n3': -0.3} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 2 probe t=18.5 toggled={'n5>n3': 2.0, 'n5>n0': 5.96, 'n2>n3': -0.27, 'n4>n0': -6.82, 'n4>n3': -1.07, 'n2>n0': -1.7} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 2 probe t=24.5 toggled={'n2>n3': 1.0, 'n2>n0': 3.0, 'n3>n0': -0.02} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 2 probe t=25.0 toggled={'n0>n3': 0.09, 'n2>n3': -1.0, 'n2>n0': -3.0} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 2 probe t=27.5 toggled={'n0>n3': -0.61} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 3 probe t=11.0 toggled={'n5>n3': -0.11, 'n5>n0': -1.89, 'n1>n0': -1.88, 'n1>n3': -0.12} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 3 probe t=12.5 toggled={'n0>n3': 0.41, 'n5>n3': -2.21, 'n5>n0': -0.92} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 3 probe t=23.0 toggled={'n0>n3': 0.36} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 4 probe t=21.5 toggled={'n0>n3': 0.31} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 4 probe t=23.0 toggled={'n0>n3': 0.21} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 4 probe t=23.5 toggled={'n3>n0': 0.07, 'n0>n3': -0.21} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]

## jitter

| scenario | arm | probe_ri_l1 | probe_vs_oracle | probe_oracle_ri_l1 | fire_ri_l1 | fire_oracle_ri_l1 | fire_proposal_changes |
|---|---|---|---|---|---|---|---|
| venue-steady-noise | base | 0.421 | - | 0.475 | - | - | - |
| venue-steady-dwell | base | 0.407 | - | 0.548 | - | - | - |
| school-steady-noise | base | 0.522 | - | 0.267 | - | - | - |
| venue-persist-k1-per-report | base | - | - | - | 1.404 | 1.348 | 0.000 |
| venue-persist-plateau | base | - | - | - | 0.961 | 1.318 | 0.000 |
| venue-surge-ramp4 | base | - | - | - | - | - | - |
| venue-worsen-with-diversity-k1-per-report | base | - | - | - | 2.268 | 2.990 | 1.000 |
| school-spread-k1-per-report | base | - | - | - | 8.841 | 2.426 | 0.000 |
| school-relay-k1-per-report | base | - | - | - | 9.305 | 1.125 | 0.333 |
| school-simultaneous-spread-k1-per-report | base | - | - | - | 7.609 | 6.147 | 0.000 |
| ring-transfer | base | 0.668 | - | 0.157 | - | - | - |
