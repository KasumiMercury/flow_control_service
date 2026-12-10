# ring_swap_after

## OD

| scenario | arm | od_total | truth_in | set_change | swap | docc | swap/od_total | top swapped pairs |
|---|---|---|---|---|---|---|---|---|
| ring-transfer | base | 1.356 | 21.326 | 0.327 | 0.044 | 2.885 | 0.033 | n0>n3 0.03, n3>n0 0.02 |
| ring-transfer | no_n3 | 2.151 | 21.326 | 0.499 | 1.728 | 1.462 | 0.803 | n3>n0 1.43, n0>n3 0.30 |

## probe

| scenario | arm | calls | with_swap | swap | swap/od_total | revert_l1 | nudge_l1 | revert_changed | nudge_changed |
|---|---|---|---|---|---|---|---|---|---|
| ring-transfer | base | 200.000 | 0.470 | 0.051 | 0.926 | 0.026 | 0.000 | 8.000 | 0.000 |
| ring-transfer | no_n3 | 200.000 | 0.505 | 1.573 | 1.264 | 0.610 | 0.000 | 34.000 | 0.000 |

## fire

| scenario | arm | calls | with_swap | swap | swap/od_total | revert_l1 | nudge_l1 | revert_changed | nudge_changed |
|---|---|---|---|---|---|---|---|---|---|

## revert_changed calls

- ring-transfer base seed 1 probe t=24.5 toggled={'n0>n3': 0.38, 'n3>n0': -0.05} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 2 probe t=13.0 toggled={'n0>n3': -0.3} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 2 probe t=27.5 toggled={'n0>n3': -0.61} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer base seed 3 probe t=12.5 toggled={'n0>n3': 0.41} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 3 probe t=23.0 toggled={'n0>n3': 0.36} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 4 probe t=21.5 toggled={'n0>n3': 0.31} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 4 probe t=23.0 toggled={'n0>n3': 0.21} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer base seed 4 probe t=23.5 toggled={'n3>n0': 0.07, 'n0>n3': -0.21} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 0 probe t=15.0 toggled={'n3>n0': -6.27} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 0 probe t=20.0 toggled={'n3>n0': 13.82} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 0 probe t=20.5 toggled={'n3>n0': -13.82} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 1 probe t=13.0 toggled={'n3>n0': -1.95} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 1 probe t=14.5 toggled={'n3>n0': -3.93} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 1 probe t=18.5 toggled={'n3>n0': 3.72} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 1 probe t=19.5 toggled={'n3>n0': -5.99} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 1 probe t=20.0 toggled={'n3>n0': 7.93} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 1 probe t=23.5 toggled={'n3>n0': 2.56} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 1 probe t=24.5 toggled={'n3>n0': -2.0} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 1 probe t=25.5 toggled={'n3>n0': 3.9} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 1 probe t=29.0 toggled={'n3>n0': 4.0} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=11.0 toggled={'n3>n0': 7.04, 'n0>n3': -0.06} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=12.0 toggled={'n3>n0': -1.5} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=15.0 toggled={'n3>n0': -1.73} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=16.5 toggled={'n3>n0': 11.78} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=18.5 toggled={'n3>n0': 2.23} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=19.0 toggled={'n3>n0': -2.23} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=24.5 toggled={'n3>n0': -1.7} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=25.5 toggled={'n3>n0': 1.46} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=26.5 toggled={'n3>n0': -0.36} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 2 probe t=27.0 toggled={'n0>n3': 0.62} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 2 probe t=27.5 toggled={'n0>n3': -0.62} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 3 probe t=10.5 toggled={'n3>n0': -4.0} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 3 probe t=13.5 toggled={'n0>n3': 0.72} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 3 probe t=15.5 toggled={'n3>n0': -4.0} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 3 probe t=18.5 toggled={'n3>n0': -6.0} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 3 probe t=26.0 toggled={'n3>n0': -8.92} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 4 probe t=13.0 toggled={'n3>n0': 3.21, 'n0>n3': -0.01} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 4 probe t=13.5 toggled={'n3>n0': -3.21} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 4 probe t=16.0 toggled={'n0>n3': 0.54} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 4 probe t=18.0 toggled={'n3>n0': 13.44} proposal=[[[], [['e0', 'CONVERT_ONEWAY']], []]] reverted=[[[], [], []]]
- ring-transfer no_n3 seed 4 probe t=18.5 toggled={'n3>n0': -13.44} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]
- ring-transfer no_n3 seed 4 probe t=21.0 toggled={'n3>n0': -3.69} proposal=[[[], [], []]] reverted=[[[], [['e0', 'CONVERT_ONEWAY']], []]]

## jitter

| scenario | arm | probe_ri_l1 | probe_vs_oracle | probe_oracle_ri_l1 | fire_ri_l1 | fire_oracle_ri_l1 | fire_proposal_changes |
|---|---|---|---|---|---|---|---|
| ring-transfer | base | 0.167 | 2.914 | 0.157 | - | - | - |
| ring-transfer | no_n3 | 1.036 | 2.817 | 0.157 | - | - | - |
