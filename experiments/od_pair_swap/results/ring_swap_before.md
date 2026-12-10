# ring_swap_before

## OD

| scenario | arm | od_total | truth_in | set_change | swap | docc | swap/od_total | top swapped pairs |
|---|---|---|---|---|---|---|---|---|
| ring-transfer | base | 2.211 | 21.326 | 0.404 | 1.465 | 2.885 | 0.663 | n2>n0 0.25, n5>n3 0.24, n5>n0 0.23 |
| ring-transfer | no_n3 | 4.777 | 21.326 | 0.760 | 5.615 | 1.462 | 1.175 | n3>n0 1.43, n5>n0 0.67, n4>n0 0.62 |

## probe

| scenario | arm | calls | with_swap | swap | swap/od_total | revert_l1 | nudge_l1 | revert_changed | nudge_changed |
|---|---|---|---|---|---|---|---|---|---|
| ring-transfer | base | 200.000 | 0.605 | 2.284 | 1.520 | 0.523 | 0.000 | 20.000 | 0.000 |
| ring-transfer | no_n3 | 200.000 | 0.770 | 5.816 | 1.509 | 1.262 | 0.000 | 38.000 | 0.000 |

## fire

| scenario | arm | calls | with_swap | swap | swap/od_total | revert_l1 | nudge_l1 | revert_changed | nudge_changed |
|---|---|---|---|---|---|---|---|---|---|

## revert_changed calls

- ring-transfer base seed 0 probe t=14.5 toggled={'n1>n0': -0.91, 'n1>n3': -0.94} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 0 probe t=20.0 toggled={'n1>n0': 0.91, 'n1>n3': 1.09, 'n3>n0': -0.09} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 0 probe t=20.5 toggled={'n0>n3': 0.02, 'n1>n0': -0.91, 'n1>n3': -1.09} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 0 probe t=22.0 toggled={'n4>n0': 1.25, 'n4>n3': 0.75, 'n1>n0': 1.23, 'n1>n3': 0.77, 'n5>n0': -0.01} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 1 probe t=14.5 toggled={'n0>n3': 0.01, 'n2>n3': -1.59, 'n2>n0': -2.4, 'n1>n3': -0.8, 'n1>n0': -1.2} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 1 probe t=24.5 toggled={'n0>n3': 0.38, 'n3>n0': -0.05} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 1 probe t=28.5 toggled={'n3>n0': 0.04, 'n1>n3': -0.62, 'n1>n0': -1.29} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 2 probe t=11.5 toggled={'n5>n3': -3.86, 'n5>n0': -3.06} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 2 probe t=12.0 toggled={'n0>n3': 0.02, 'n2>n0': -2.19, 'n2>n3': -1.38} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 2 probe t=13.0 toggled={'n0>n3': -0.3} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 2 probe t=18.5 toggled={'n5>n3': 2.0, 'n5>n0': 5.96, 'n2>n0': -1.7, 'n4>n3': -1.07, 'n2>n3': -0.27, 'n4>n0': -6.82} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 2 probe t=24.5 toggled={'n2>n0': 3.0, 'n2>n3': 1.0, 'n3>n0': -0.02} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 2 probe t=25.0 toggled={'n0>n3': 0.09, 'n2>n0': -3.0, 'n2>n3': -1.0} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 2 probe t=27.5 toggled={'n0>n3': -0.61} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 3 probe t=11.0 toggled={'n1>n3': -0.12, 'n5>n3': -0.11, 'n5>n0': -1.89, 'n1>n0': -1.88} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 3 probe t=12.5 toggled={'n0>n3': 0.41, 'n5>n3': -2.21, 'n5>n0': -0.92} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 3 probe t=23.0 toggled={'n0>n3': 0.36} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 4 probe t=21.5 toggled={'n0>n3': 0.31} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 4 probe t=23.0 toggled={'n0>n3': 0.21} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 4 probe t=23.5 toggled={'n3>n0': 0.07, 'n0>n3': -0.21} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 0 probe t=11.5 toggled={'n5>n0': 3.66, 'n1>n0': 5.49, 'n4>n3': -7.86} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 0 probe t=13.0 toggled={'n2>n3': 7.9, 'n5>n3': 3.85, 'n1>n0': -1.71, 'n3>n0': -5.15} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 0 probe t=15.0 toggled={'n4>n3': 1.91, 'n4>n0': 0.09, 'n5>n3': 3.82, 'n3>n0': -6.27} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 0 probe t=20.5 toggled={'n1>n0': -1.97, 'n3>n0': -13.82} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 1 probe t=14.0 toggled={'n3>n0': 3.93, 'n2>n0': 3.93, 'n5>n0': -1.96} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 1 probe t=14.5 toggled={'n1>n0': -1.96, 'n3>n0': -3.93, 'n2>n0': -3.93} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 1 probe t=18.5 toggled={'n1>n0': 1.86, 'n3>n0': 3.72, 'n5>n0': 1.86} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 1 probe t=19.5 toggled={'n1>n0': -3.99, 'n3>n0': -5.99, 'n2>n0': -2.0} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 1 probe t=20.0 toggled={'n3>n0': 7.93} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 1 probe t=23.5 toggled={'n1>n0': 0.85, 'n3>n0': 2.56} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 1 probe t=24.5 toggled={'n3>n0': -2.0} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 1 probe t=25.5 toggled={'n3>n0': 3.9} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 1 probe t=28.5 toggled={'n4>n0': 2.0, 'n1>n3': -1.86} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 1 probe t=29.0 toggled={'n3>n0': 4.0, 'n2>n0': 2.0, 'n1>n0': -2.0} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=11.0 toggled={'n3>n0': 7.04, 'n2>n0': 1.17, 'n5>n0': 4.69, 'n0>n3': -0.06} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=12.0 toggled={'n3>n0': -1.5, 'n2>n0': -2.99} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=15.0 toggled={'n1>n0': -1.73, 'n3>n0': -1.73, 'n5>n0': -3.46} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=16.5 toggled={'n3>n0': 11.78, 'n2>n3': -9.99, 'n4>n3': -1.99, 'n5>n3': -3.99} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=18.5 toggled={'n3>n0': 2.23, 'n5>n0': 6.69, 'n2>n3': -1.84, 'n2>n0': -0.16, 'n4>n0': -0.81, 'n4>n3': -7.19} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=19.0 toggled={'n3>n0': -2.23, 'n5>n0': -6.69} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=23.0 toggled={'n1>n3': 8.76, 'n1>n0': 1.24} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=23.5 toggled={'n4>n0': -0.35, 'n4>n3': -1.65} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=25.0 toggled={'n2>n3': -3.15, 'n2>n0': -0.85} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=25.5 toggled={'n1>n0': 1.46, 'n3>n0': 1.46, 'n2>n0': 1.46, 'n5>n0': 1.46} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=26.5 toggled={'n3>n0': -0.36, 'n2>n0': -0.36, 'n4>n0': -0.71} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=27.0 toggled={'n0>n3': 0.62} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=27.5 toggled={'n0>n3': -0.62} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 3 probe t=13.5 toggled={'n0>n3': 0.72} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 3 probe t=15.5 toggled={'n3>n0': -4.0, 'n2>n0': -4.0} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 3 probe t=16.0 toggled={'n1>n0': 3.99, 'n3>n0': 11.96, 'n5>n0': 1.99} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 3 probe t=26.0 toggled={'n4>n0': 1.97, 'n3>n0': -8.92, 'n2>n0': -2.23, 'n5>n0': -2.23} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 4 probe t=11.0 toggled={'n2>n0': 0.15, 'n2>n3': 1.85} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 4 probe t=13.0 toggled={'n3>n0': 3.21, 'n5>n0': 5.36, 'n4>n0': 2.14, 'n0>n3': -0.01} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 4 probe t=13.5 toggled={'n2>n3': 7.96, 'n3>n0': -3.21, 'n5>n0': -5.36, 'n4>n0': -2.14} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 4 probe t=16.0 toggled={'n0>n3': 0.54} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 4 probe t=18.0 toggled={'n1>n0': 3.84, 'n3>n0': 13.44, 'n4>n3': -1.37} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 4 probe t=21.0 toggled={'n1>n0': -5.52, 'n3>n0': -3.69, 'n4>n0': -12.91} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 4 probe t=24.0 toggled={'n1>n0': -1.9, 'n5>n0': -0.95, 'n4>n0': -0.95} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]

## jitter

| scenario | arm | probe_ri_l1 | probe_vs_oracle | probe_oracle_ri_l1 | fire_ri_l1 | fire_oracle_ri_l1 | fire_proposal_changes |
|---|---|---|---|---|---|---|---|
| ring-transfer | base | 0.668 | 2.682 | 0.157 | - | - | - |
| ring-transfer | no_n3 | 1.603 | 2.610 | 0.157 | - | - | - |
