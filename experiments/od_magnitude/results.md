# 結果の表

`analyze.py` の出力をそのまま置いた。

## steady

| scenario | arm | OD/truth | OD CV | OD err | probe_ri_l1 | lift | fire_ri_l1 | oracle fire_ri_l1 | fire vs oracle | fire OD/truth | demand CV ratio | resid | fires = base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| school-steady-noise | base | 0.03 | 1.58 | 0.97 | 0.52 | 1.00 | - | - | - | - | 6.54 | - | yes |
| school-steady-noise | win | 0.03 | 1.58 | 0.97 | 0.58 | 1.00 | - | - | - | - | 6.54 | - | yes |
| school-steady-noise | odwin | 0.02 | 1.40 | 0.98 | 0.44 | 1.00 | - | - | - | - | 5.77 | - | yes |
| school-steady-noise | odwin+win | 0.02 | 1.40 | 0.98 | 0.45 | 1.00 | - | - | - | - | 5.77 | - | yes |
| school-steady-noise | dead_end | 0.11 | 0.81 | 0.89 | 1.92 | 0.95 | - | - | - | - | 3.35 | - | yes |
| school-steady-noise | dead_end+win | 0.11 | 0.81 | 0.89 | 1.72 | 0.96 | - | - | - | - | 3.35 | - | yes |
| venue-steady-noise | base | 0.99 | 0.33 | 0.26 | 0.42 | 0.38 | - | - | - | - | 1.08 | - | yes |
| venue-steady-noise | win | 0.99 | 0.33 | 0.26 | 0.37 | 0.41 | - | - | - | - | 1.08 | - | yes |
| venue-steady-noise | odwin | 0.98 | 0.04 | 0.03 | 0.48 | 0.37 | - | - | - | - | 0.14 | - | yes |
| venue-steady-noise | odwin+win | 0.98 | 0.04 | 0.03 | 0.02 | 0.38 | - | - | - | - | 0.14 | - | yes |
| venue-steady-noise | dead_end | 0.99 | 0.33 | 0.26 | 0.42 | 0.38 | - | - | - | - | 1.08 | - | yes |
| venue-steady-noise | dead_end+win | 0.99 | 0.33 | 0.26 | 0.37 | 0.41 | - | - | - | - | 1.08 | - | yes |

## fires

| scenario | arm | OD/truth | OD CV | OD err | probe_ri_l1 | lift | fire_ri_l1 | oracle fire_ri_l1 | fire vs oracle | fire OD/truth | demand CV ratio | resid | fires = base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| school-spread-k1-per-report | base | 0.03 | 1.11 | 0.97 | - | 0.70 | 8.84 | - | 10.45 | 0.04 | 2.82 | - | yes |
| school-spread-k1-per-report | win | 0.03 | 1.11 | 0.97 | - | 0.66 | 8.45 | - | 10.05 | 0.04 | 2.82 | - | yes |
| school-spread-k1-per-report | odwin | 0.03 | 1.03 | 0.97 | - | 0.71 | 8.81 | - | 10.44 | 0.03 | 2.60 | - | yes |
| school-spread-k1-per-report | odwin+win | 0.03 | 1.03 | 0.97 | - | 0.68 | 8.48 | - | 10.03 | 0.03 | 2.60 | - | yes |
| venue-fill-drain | base | 0.99 | 0.34 | 0.26 | - | - | - | - | - | - | 1.08 | - | yes |
| venue-fill-drain | win | 0.99 | 0.34 | 0.26 | - | - | - | - | - | - | 1.08 | - | yes |
| venue-fill-drain | odwin | 0.99 | 0.09 | 0.07 | - | - | - | - | - | - | 0.29 | - | yes |
| venue-fill-drain | odwin+win | 0.99 | 0.09 | 0.07 | - | - | - | - | - | - | 0.29 | - | yes |
| venue-persist-plateau | base | 1.01 | 0.34 | 0.17 | - | 0.29 | 0.96 | - | 0.42 | 1.10 | 1.02 | - | yes |
| venue-persist-plateau | win | 1.01 | 0.34 | 0.17 | - | 0.13 | 0.67 | - | 0.34 | 1.10 | 1.02 | - | yes |
| venue-persist-plateau | odwin | 0.93 | 0.31 | 0.09 | - | 0.62 | 2.92 | - | 1.16 | 0.71 | 0.94 | - | yes |
| venue-persist-plateau | odwin+win | 0.93 | 0.31 | 0.09 | - | 0.35 | 1.74 | - | 0.92 | 0.71 | 0.94 | - | yes |
| venue-persist-plateau-cold5 | base | 0.99 | 0.32 | 0.18 | - | 0.51 | - | - | 0.38 | 0.85 | 1.03 | - | yes |
| venue-persist-plateau-cold5 | win | 0.99 | 0.32 | 0.18 | - | 0.37 | - | - | 0.29 | 0.85 | 1.03 | - | yes |
| venue-persist-plateau-cold5 | odwin | 0.86 | 0.30 | 0.16 | - | 0.63 | - | - | 0.56 | 0.70 | 0.94 | - | yes |
| venue-persist-plateau-cold5 | odwin+win | 0.86 | 0.30 | 0.16 | - | 0.43 | - | - | 0.33 | 0.70 | 0.94 | - | yes |
| venue-surge-ramp4 | base | 1.01 | 0.45 | 0.19 | - | 0.18 | - | - | 0.55 | 0.84 | 1.02 | - | yes |
| venue-surge-ramp4 | win | 1.01 | 0.45 | 0.19 | - | 0.12 | - | - | 0.50 | 0.84 | 1.02 | - | yes |
| venue-surge-ramp4 | odwin | 0.87 | 0.41 | 0.15 | - | 0.28 | - | - | 0.92 | 0.53 | 0.92 | - | yes |
| venue-surge-ramp4 | odwin+win | 0.87 | 0.41 | 0.15 | - | 0.20 | - | - | 0.83 | 0.53 | 0.92 | - | yes |
| venue-surge-ramp4-hist0 | base | 0.99 | 0.45 | 0.19 | - | - | - | - | - | - | 1.02 | - | yes |
| venue-surge-ramp4-hist0 | win | 0.99 | 0.45 | 0.19 | - | - | - | - | - | - | 1.02 | - | yes |
| venue-surge-ramp4-hist0 | odwin | 0.86 | 0.40 | 0.16 | - | - | - | - | - | - | 0.91 | - | yes |
| venue-surge-ramp4-hist0 | odwin+win | 0.86 | 0.40 | 0.16 | - | - | - | - | - | - | 0.91 | - | yes |
| venue-surge-step3 | base | 1.00 | 0.39 | 0.21 | - | 0.00 | - | - | 0.78 | 1.42 | 1.02 | - | yes |
| venue-surge-step3 | win | 1.00 | 0.39 | 0.21 | - | 0.00 | - | - | 0.78 | 1.42 | 1.02 | - | yes |
| venue-surge-step3 | odwin | 0.90 | 0.30 | 0.12 | - | 0.00 | - | - | 0.00 | 0.59 | 0.80 | - | yes |
| venue-surge-step3 | odwin+win | 0.90 | 0.30 | 0.12 | - | 0.00 | - | - | 0.00 | 0.59 | 0.80 | - | yes |

## variants

| scenario | arm | OD/truth | OD CV | OD err | probe_ri_l1 | lift | fire_ri_l1 | oracle fire_ri_l1 | fire vs oracle | fire OD/truth | demand CV ratio | resid | fires = base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| school-steady-noise | odwin5 | 0.03 | 1.44 | 0.97 | 0.44 | 1.00 | - | - | - | - | 5.96 | - | yes |
| school-steady-noise | odwinols | 0.03 | 1.43 | 0.97 | 0.44 | 1.00 | - | - | - | - | 5.89 | - | yes |
| school-steady-noise | odwin5+win | 0.03 | 1.44 | 0.97 | 0.46 | 1.00 | - | - | - | - | 5.96 | - | yes |
| school-steady-noise | odwinols+win | 0.03 | 1.43 | 0.97 | 0.46 | 1.00 | - | - | - | - | 5.89 | - | yes |
| school-steady-noise | odwin5+win5 | 0.03 | 1.44 | 0.97 | 0.46 | 1.00 | - | - | - | - | 5.96 | - | yes |
| school-steady-noise | odwinols+winols | 0.03 | 1.43 | 0.97 | 0.46 | 1.00 | - | - | - | - | 5.89 | - | yes |
| school-steady-noise | win5 | 0.03 | 1.58 | 0.97 | 0.58 | - | - | - | - | - | 6.54 | - | yes |
| school-steady-noise | winols | 0.03 | 1.58 | 0.97 | 0.57 | - | - | - | - | - | 6.54 | - | yes |
| venue-persist-plateau | odwin5 | 0.99 | 0.28 | 0.06 | - | 0.39 | 1.88 | - | 0.43 | 0.90 | 0.84 | - | yes |
| venue-persist-plateau | odwinols | 1.00 | 0.29 | 0.07 | - | 0.40 | 2.08 | - | 0.46 | 0.90 | 0.87 | - | yes |
| venue-persist-plateau | odwin5+win | 0.99 | 0.28 | 0.06 | - | 0.17 | 1.16 | - | 0.36 | 0.90 | 0.84 | - | yes |
| venue-persist-plateau | odwinols+win | 1.00 | 0.29 | 0.07 | - | 0.19 | 1.34 | - | 0.40 | 0.90 | 0.87 | - | yes |
| venue-persist-plateau | odwin5+win5 | 0.99 | 0.28 | 0.06 | - | 0.26 | 1.36 | - | 0.39 | 0.90 | 0.84 | - | yes |
| venue-persist-plateau | odwinols+winols | 1.00 | 0.29 | 0.07 | - | 0.27 | 1.51 | - | 0.42 | 0.90 | 0.87 | - | yes |
| venue-persist-plateau | win5 | 1.01 | 0.34 | 0.17 | - | - | 0.69 | - | 0.37 | 1.10 | 1.02 | - | yes |
| venue-persist-plateau | winols | 1.01 | 0.34 | 0.17 | - | - | 0.67 | - | 0.37 | 1.10 | 1.02 | - | yes |
| venue-persist-plateau-cold5 | odwin5 | 0.96 | 0.27 | 0.08 | - | 0.59 | - | - | 0.45 | 0.76 | 0.87 | - | yes |
| venue-persist-plateau-cold5 | odwinols | 1.02 | 0.28 | 0.09 | - | 0.54 | - | - | 0.30 | 0.83 | 0.89 | - | yes |
| venue-persist-plateau-cold5 | odwin5+win | 0.96 | 0.27 | 0.08 | - | 0.41 | - | - | 0.25 | 0.76 | 0.87 | - | yes |
| venue-persist-plateau-cold5 | odwinols+win | 1.02 | 0.28 | 0.09 | - | 0.38 | - | - | 0.17 | 0.83 | 0.89 | - | yes |
| venue-persist-plateau-cold5 | odwin5+win5 | 0.96 | 0.27 | 0.08 | - | 0.48 | - | - | 0.33 | 0.76 | 0.87 | - | yes |
| venue-persist-plateau-cold5 | odwinols+winols | 1.02 | 0.28 | 0.09 | - | 0.50 | - | - | 0.32 | 0.83 | 0.89 | - | yes |
| venue-persist-plateau-cold5 | win5 | 0.99 | 0.32 | 0.18 | - | - | - | - | 0.36 | 0.85 | 1.03 | - | yes |
| venue-persist-plateau-cold5 | winols | 0.99 | 0.32 | 0.18 | - | - | - | - | 0.42 | 0.85 | 1.03 | - | yes |
| venue-steady-noise | odwin5 | 0.98 | 0.09 | 0.07 | 0.48 | 0.37 | - | - | - | - | 0.30 | - | yes |
| venue-steady-noise | odwinols | 0.98 | 0.08 | 0.06 | 0.48 | 0.37 | - | - | - | - | 0.25 | - | yes |
| venue-steady-noise | odwin5+win | 0.98 | 0.09 | 0.07 | 0.04 | 0.38 | - | - | - | - | 0.30 | - | yes |
| venue-steady-noise | odwinols+win | 0.98 | 0.08 | 0.06 | 0.03 | 0.38 | - | - | - | - | 0.25 | - | yes |
| venue-steady-noise | odwin5+win5 | 0.98 | 0.09 | 0.07 | 0.04 | 0.39 | - | - | - | - | 0.30 | - | yes |
| venue-steady-noise | odwinols+winols | 0.98 | 0.08 | 0.06 | 0.03 | 0.39 | - | - | - | - | 0.25 | - | yes |
| venue-steady-noise | win5 | 0.99 | 0.33 | 0.26 | 0.37 | - | - | - | - | - | 1.08 | - | yes |
| venue-steady-noise | winols | 0.99 | 0.33 | 0.26 | 0.37 | - | - | - | - | - | 1.08 | - | yes |
| venue-surge-ramp4 | odwin5 | 0.98 | 0.40 | 0.07 | - | 0.18 | - | - | 0.56 | 0.82 | 0.90 | - | yes |
| venue-surge-ramp4 | odwinols | 1.01 | 0.42 | 0.10 | - | 0.19 | - | - | 0.62 | 0.80 | 0.96 | - | yes |
| venue-surge-ramp4 | odwin5+win | 0.98 | 0.40 | 0.07 | - | 0.12 | - | - | 0.51 | 0.82 | 0.90 | - | yes |
| venue-surge-ramp4 | odwinols+win | 1.01 | 0.42 | 0.10 | - | 0.12 | - | - | 0.57 | 0.80 | 0.96 | - | yes |
| venue-surge-ramp4 | odwin5+win5 | 0.98 | 0.40 | 0.07 | - | 0.18 | - | - | 0.55 | 0.82 | 0.90 | - | yes |
| venue-surge-ramp4 | odwinols+winols | 1.01 | 0.42 | 0.10 | - | 0.19 | - | - | 0.64 | 0.80 | 0.96 | - | yes |
| venue-surge-ramp4 | win5 | 1.01 | 0.45 | 0.19 | - | - | - | - | 0.55 | 0.84 | 1.02 | - | yes |
| venue-surge-ramp4 | winols | 1.01 | 0.45 | 0.19 | - | - | - | - | 0.55 | 0.84 | 1.02 | - | yes |
| venue-surge-step3 | odwin5 | 0.98 | 0.30 | 0.08 | - | 0.00 | - | - | 0.00 | 0.98 | 0.80 | - | yes |
| venue-surge-step3 | odwinols | 1.00 | 0.32 | 0.09 | - | 0.00 | - | - | 0.00 | 0.86 | 0.83 | - | yes |
| venue-surge-step3 | odwin5+win | 0.98 | 0.30 | 0.08 | - | 0.00 | - | - | 0.00 | 0.98 | 0.80 | - | yes |
| venue-surge-step3 | odwinols+win | 1.00 | 0.32 | 0.09 | - | 0.00 | - | - | 0.00 | 0.86 | 0.83 | - | yes |
| venue-surge-step3 | odwin5+win5 | 0.98 | 0.30 | 0.08 | - | 0.00 | - | - | 0.00 | 0.98 | 0.80 | - | yes |
| venue-surge-step3 | odwinols+winols | 1.00 | 0.32 | 0.09 | - | 0.00 | - | - | 0.00 | 0.86 | 0.83 | - | yes |
| venue-surge-step3 | win5 | 1.00 | 0.39 | 0.21 | - | - | - | - | 0.78 | 1.42 | 1.02 | - | yes |
| venue-surge-step3 | winols | 1.00 | 0.39 | 0.21 | - | - | - | - | 0.78 | 1.42 | 1.02 | - | yes |

## recheck

| scenario | arm | OD/truth | OD CV | OD err | probe_ri_l1 | lift | fire_ri_l1 | oracle fire_ri_l1 | fire vs oracle | fire OD/truth | demand CV ratio | resid | fires = base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ring-transfer | base | 0.10 | 1.35 | 0.90 | - | - | - | - | - | - | 3.90 | 3.72 | yes |
| ring-transfer | win | 0.10 | 1.35 | 0.90 | - | - | - | - | - | - | 3.90 | 3.72 | yes |
| ring-transfer | odwinols | 0.08 | 1.37 | 0.92 | - | - | - | - | - | - | 3.97 | 1.28 | yes |
| ring-transfer | odwinols+win | 0.08 | 1.37 | 0.92 | - | - | - | - | - | - | 3.97 | 1.28 | yes |
| ring-transfer | odwin5 | 0.08 | 1.34 | 0.92 | - | - | - | - | - | - | 3.87 | 1.46 | yes |
| venue-fill-drain | base | 0.99 | 0.34 | 0.26 | - | - | - | - | - | - | 1.08 | 0.17 | yes |
| venue-fill-drain | win | 0.99 | 0.34 | 0.26 | - | - | - | - | - | - | 1.08 | 0.17 | yes |
| venue-fill-drain | odwinols | 0.98 | 0.12 | 0.09 | - | - | - | - | - | - | 0.37 | 0.07 | yes |
| venue-fill-drain | odwinols+win | 0.98 | 0.12 | 0.09 | - | - | - | - | - | - | 0.37 | 0.07 | yes |
| venue-fill-drain | odwin5 | 0.98 | 0.12 | 0.09 | - | - | - | - | - | - | 0.40 | 0.06 | yes |
| venue-fill-drain-clean | base | 1.00 | 0.09 | 0.02 | - | - | - | - | - | - | 1.78 | 0.01 | yes |
| venue-fill-drain-clean | win | 1.00 | 0.09 | 0.02 | - | - | - | - | - | - | 1.78 | 0.01 | yes |
| venue-fill-drain-clean | odwinols | 1.00 | 0.08 | 0.05 | - | - | - | - | - | - | 1.56 | 0.02 | yes |
| venue-fill-drain-clean | odwinols+win | 1.00 | 0.08 | 0.05 | - | - | - | - | - | - | 1.56 | 0.02 | yes |
| venue-fill-drain-clean | odwin5 | 1.00 | 0.09 | 0.03 | - | - | - | - | - | - | 1.63 | 0.00 | yes |
| venue-persist-plateau | base | 1.01 | 0.34 | 0.17 | - | 0.29 | 0.96 | 1.32 | 0.42 | 1.10 | 1.02 | 0.11 | yes |
| venue-persist-plateau | win | 1.01 | 0.34 | 0.17 | - | 0.13 | 0.67 | 0.78 | 0.34 | 1.10 | 1.02 | 0.11 | yes |
| venue-persist-plateau | odwinols | 1.00 | 0.29 | 0.07 | - | 0.40 | 2.08 | 1.32 | 0.46 | 0.90 | 0.87 | 0.04 | yes |
| venue-persist-plateau | odwinols+win | 1.00 | 0.29 | 0.07 | - | 0.19 | 1.34 | 0.78 | 0.40 | 0.90 | 0.87 | 0.04 | yes |
| venue-persist-plateau | odwin5 | 0.99 | 0.28 | 0.06 | - | - | 1.88 | 1.32 | 0.43 | 0.90 | 0.84 | 0.04 | yes |
| venue-steady-dip | base | 0.99 | 0.35 | 0.26 | - | - | - | - | - | - | 1.07 | 0.17 | yes |
| venue-steady-dip | win | 0.99 | 0.35 | 0.26 | - | - | - | - | - | - | 1.07 | 0.17 | yes |
| venue-steady-dip | odwinols | 0.98 | 0.13 | 0.10 | - | - | - | - | - | - | 0.39 | 0.07 | yes |
| venue-steady-dip | odwinols+win | 0.98 | 0.13 | 0.10 | - | - | - | - | - | - | 0.39 | 0.07 | yes |
| venue-steady-dip | odwin5 | 0.98 | 0.13 | 0.09 | - | - | - | - | - | - | 0.41 | 0.07 | yes |
| venue-surge-step3 | base | 1.00 | 0.39 | 0.21 | - | 0.00 | - | - | 0.78 | 1.42 | 1.02 | 0.13 | yes |
| venue-surge-step3 | win | 1.00 | 0.39 | 0.21 | - | 0.00 | - | - | 0.78 | 1.42 | 1.02 | 0.13 | yes |
| venue-surge-step3 | odwinols | 1.00 | 0.32 | 0.09 | - | 0.00 | - | - | 0.00 | 0.86 | 0.83 | 0.04 | yes |
| venue-surge-step3 | odwinols+win | 1.00 | 0.32 | 0.09 | - | 0.00 | - | - | 0.00 | 0.86 | 0.83 | 0.04 | yes |
| venue-surge-step3 | odwin5 | 0.98 | 0.30 | 0.08 | - | - | - | - | 0.00 | 0.98 | 0.80 | 0.05 | yes |

## persist10

| scenario | arm | OD/truth | OD CV | OD err | probe_ri_l1 | lift | fire_ri_l1 | oracle fire_ri_l1 | fire vs oracle | fire OD/truth | demand CV ratio | resid | fires = base |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| venue-persist-plateau | base | 0.99 | 0.34 | 0.17 | - | 0.28 | 1.26 | 1.25 | 0.46 | 1.05 | 1.03 | 0.11 | yes |
| venue-persist-plateau | win | 0.99 | 0.34 | 0.17 | - | 0.13 | 0.86 | 0.77 | 0.39 | 1.05 | 1.03 | 0.11 | yes |
| venue-persist-plateau | winols | 0.99 | 0.34 | 0.17 | - | 0.19 | 0.99 | 0.89 | 0.43 | 1.05 | 1.03 | 0.11 | yes |
| venue-persist-plateau | odwinols | 0.99 | 0.29 | 0.07 | - | 0.38 | 1.95 | 1.25 | 0.45 | 0.89 | 0.87 | 0.04 | yes |
| venue-persist-plateau | odwinols+win | 0.99 | 0.29 | 0.07 | - | 0.20 | 1.29 | 0.77 | 0.40 | 0.89 | 0.87 | 0.04 | yes |
| venue-persist-plateau | odwinols+winols | 0.99 | 0.29 | 0.07 | - | 0.27 | 1.48 | 0.89 | 0.42 | 0.89 | 0.87 | 0.04 | yes |
| venue-worsen-with-diversity-k1-per-report | base | 1.00 | 0.53 | 0.12 | - | 0.19 | 2.52 | 2.99 | 0.40 | 0.98 | 1.00 | 0.09 | yes |
| venue-worsen-with-diversity-k1-per-report | win | 1.00 | 0.53 | 0.12 | - | 0.07 | 1.85 | 2.21 | 0.33 | 0.98 | 1.00 | 0.09 | yes |
| venue-worsen-with-diversity-k1-per-report | winols | 1.00 | 0.53 | 0.12 | - | 0.12 | 2.13 | 2.51 | 0.37 | 0.98 | 1.00 | 0.09 | yes |
| venue-worsen-with-diversity-k1-per-report | odwinols | 1.00 | 0.53 | 0.08 | - | 0.27 | 3.63 | 2.97 | 0.34 | 0.94 | 1.01 | 0.03 | yes |
| venue-worsen-with-diversity-k1-per-report | odwinols+win | 1.00 | 0.53 | 0.08 | - | 0.13 | 2.77 | 2.19 | 0.31 | 0.94 | 1.01 | 0.03 | yes |
| venue-worsen-with-diversity-k1-per-report | odwinols+winols | 1.00 | 0.53 | 0.08 | - | 0.19 | 3.12 | 2.49 | 0.33 | 0.94 | 1.01 | 0.03 | yes |

## explain

```
{"scenario": "school-steady-noise", "arm": "base", "runs": 5, "ratio": 0.029, "od_cv": 1.582, "entry_cv": 0.895, "sample_cv": 0.372, "corr_entry": 0.408, "od_over_entry": 0.282, "resid": 0.77}
{"scenario": "school-steady-noise", "arm": "camera_off", "runs": 5, "ratio": 0.024, "od_cv": 1.737, "entry_cv": 0.709, "sample_cv": 0.323, "corr_entry": 0.375, "od_over_entry": 0.243, "resid": 0.866}
{"scenario": "school-steady-noise", "arm": "camera_off+crowd_regular", "runs": 5, "ratio": 0.0, "od_cv": null, "entry_cv": 0.0, "sample_cv": 0.1, "corr_entry": null, "od_over_entry": 0.0, "resid": 1.0}
{"scenario": "school-steady-noise", "arm": "crowd_regular", "runs": 5, "ratio": 0.026, "od_cv": 1.076, "entry_cv": 0.43, "sample_cv": 0.201, "corr_entry": 0.336, "od_over_entry": 0.262, "resid": 0.743}
{"scenario": "school-steady-noise", "arm": "oracle_stay", "runs": 5, "ratio": 0.875, "od_cv": 0.173, "entry_cv": 0.895, "sample_cv": 0.372, "corr_entry": 0.225, "od_over_entry": 8.733, "resid": 0.174}
{"scenario": "venue-persist-plateau", "arm": "base", "runs": 5, "ratio": 1.005, "od_cv": 0.341, "entry_cv": 0.341, "sample_cv": 0.425, "corr_entry": 1.0, "od_over_entry": 0.998, "resid": 0.111}
{"scenario": "venue-persist-plateau", "arm": "camera_off", "runs": 5, "ratio": 1.009, "od_cv": 0.324, "entry_cv": 0.324, "sample_cv": 0.405, "corr_entry": 1.0, "od_over_entry": 1.0, "resid": 0.0}
{"scenario": "venue-persist-plateau", "arm": "camera_off+crowd_regular", "runs": 5, "ratio": 0.999, "od_cv": 0.257, "entry_cv": 0.257, "sample_cv": 0.332, "corr_entry": 1.0, "od_over_entry": 1.0, "resid": 0.0}
{"scenario": "venue-persist-plateau", "arm": "crowd_regular", "runs": 5, "ratio": 0.996, "od_cv": 0.28, "entry_cv": 0.28, "sample_cv": 0.355, "corr_entry": 1.0, "od_over_entry": 0.998, "resid": 0.11}
{"scenario": "venue-persist-plateau", "arm": "oracle_stay", "runs": 5, "ratio": 1.008, "od_cv": 0.341, "entry_cv": 0.341, "sample_cv": 0.425, "corr_entry": 1.0, "od_over_entry": 1.0, "resid": 0.11}
{"scenario": "venue-steady-noise", "arm": "base", "runs": 5, "ratio": 0.988, "od_cv": 0.333, "entry_cv": 0.334, "sample_cv": 0.505, "corr_entry": 0.999, "od_over_entry": 0.997, "resid": 0.162}
{"scenario": "venue-steady-noise", "arm": "camera_off", "runs": 5, "ratio": 0.991, "od_cv": 0.29, "entry_cv": 0.29, "sample_cv": 0.425, "corr_entry": 1.0, "od_over_entry": 1.0, "resid": 0.0}
{"scenario": "venue-steady-noise", "arm": "camera_off+crowd_regular", "runs": 5, "ratio": 1.0, "od_cv": 0.005, "entry_cv": 0.005, "sample_cv": 0.011, "corr_entry": 1.0, "od_over_entry": 1.0, "resid": 0.0}
{"scenario": "venue-steady-noise", "arm": "crowd_regular", "runs": 5, "ratio": 0.999, "od_cv": 0.164, "entry_cv": 0.165, "sample_cv": 0.232, "corr_entry": 0.998, "od_over_entry": 0.998, "resid": 0.161}
{"scenario": "venue-steady-noise", "arm": "oracle_stay", "runs": 5, "ratio": 0.992, "od_cv": 0.333, "entry_cv": 0.334, "sample_cv": 0.505, "corr_entry": 0.999, "od_over_entry": 1.001, "resid": 0.161}
```
