# drain

Cells: mixed-origin OD estimate/truth, e = mixed-origin pair L1 error,
L = L1 error of all pairs vs all-movement truth (incl. ext->ext). Per-window means.
half rise = minutes from drain onset until the drained node's origin OD first reaches 3 (half of 6).

## venue-fill-drain

| arm | steady | fill | hold | drain | tail | settle | half rise (min) |
|---|---|---|---|---|---|---|---|
| base | 1.38/0 e1.38 L25.5 | 0.60/0 e0.60 L26.9 | 1.13/0 e1.13 L26.1 | 6.92/6 e4.40 L28.4 | 2.80/0 e2.80 L26.9 | 1.00/0 e1.00 L25.1 | hallA:0.2 |
| mixed_net | 0.11/0 e0.11 L24.2 | 0.06/0 e0.06 L26.4 | 0.17/0 e0.17 L25.2 | 4.44/6 e1.83 L25.9 | 2.76/0 e2.76 L26.8 | 0.11/0 e0.11 L24.2 | hallA:2.8 |
| mixed_min | 0.04/0 e0.04 L24.2 | 0.02/0 e0.02 L26.4 | 0.06/0 e0.06 L25.1 | 3.20/6 e2.91 L27.0 | 1.24/0 e1.24 L25.3 | 0.04/0 e0.04 L24.2 | hallA:3.0 |
| b2b | 1.38/0 e1.38 L7.9 | 0.60/0 e0.60 L9.6 | 1.13/0 e1.13 L8.8 | 6.92/6 e4.40 L10.7 | 2.80/0 e2.80 L10.0 | 1.00/0 e1.00 L7.8 | hallA:0.2 |
| b2b+mixed_net | 0.03/0 e0.03 L6.5 | 0.01/0 e0.01 L9.0 | 0.11/0 e0.11 L7.8 | 4.40/6 e1.80 L8.1 | 2.71/0 e2.71 L9.9 | 0.04/0 e0.04 L6.9 | hallA:2.8 |
| b2b+mixed_min | 0.01/0 e0.01 L6.5 | 0.00/0 e0.00 L9.0 | 0.04/0 e0.04 L7.8 | 3.19/6 e2.90 L9.2 | 1.21/0 e1.21 L8.4 | 0.02/0 e0.02 L6.8 | hallA:3.0 |

## venue-fill-drain-clean

| arm | steady | fill | hold | drain | tail | settle | half rise (min) |
|---|---|---|---|---|---|---|---|
| base | 0.00/0 e0.00 L24.0 | 0.00/0 e0.00 L25.6 | 0.00/0 e0.00 L24.8 | 5.70/6 e0.30 L24.3 | 0.50/0 e0.50 L24.5 | 0.00/0 e0.00 L24.0 | hallA:0.5 |
| mixed_net | 0.00/0 e0.00 L24.0 | 0.00/0 e0.00 L25.6 | 0.00/0 e0.00 L24.8 | 4.35/6 e1.65 L25.6 | 2.75/0 e2.75 L26.8 | 0.00/0 e0.00 L24.0 | hallA:2.5 |
| mixed_min | 0.00/0 e0.00 L24.0 | 0.00/0 e0.00 L25.6 | 0.00/0 e0.00 L24.8 | 4.35/6 e1.65 L25.6 | 0.50/0 e0.50 L24.5 | 0.00/0 e0.00 L24.0 | hallA:2.5 |
| b2b | 0.00/0 e0.00 L0.0 | 0.00/0 e0.00 L3.0 | 0.00/0 e0.00 L1.5 | 5.70/6 e0.30 L0.3 | 0.50/0 e0.50 L0.5 | 0.00/0 e0.00 L0.0 | hallA:0.5 |
| b2b+mixed_net | 0.00/0 e0.00 L0.0 | 0.00/0 e0.00 L3.0 | 0.00/0 e0.00 L1.5 | 4.34/6 e1.66 L1.7 | 2.74/0 e2.74 L2.7 | 0.00/0 e0.00 L0.0 | hallA:2.5 |
| b2b+mixed_min | 0.00/0 e0.00 L0.0 | 0.00/0 e0.00 L3.0 | 0.00/0 e0.00 L1.5 | 4.34/6 e1.66 L1.7 | 0.50/0 e0.50 L0.5 | 0.00/0 e0.00 L0.0 | hallA:2.5 |

## ring-transfer

| arm | steady | n0 drains | tail 1 | hold | n3 drains | tail 2 | settle | half rise (min) |
|---|---|---|---|---|---|---|---|---|
| base | 1.59/20 e18.49 L21.1 | 6.82/26 e20.50 L22.6 | 3.83/20 e17.57 L19.8 | 1.82/20 e18.42 L21.3 | 6.32/26 e20.67 L22.8 | 3.45/20 e17.71 L21.1 | 1.60/20 e18.76 L21.2 | n0:1.0 n3:0.8 |
| mixed_net | 0.05/20 e19.95 L21.4 | 4.30/26 e21.70 L21.7 | 2.69/20 e17.31 L17.5 | 0.08/20 e19.92 L21.2 | 4.29/26 e21.71 L21.8 | 2.80/20 e17.20 L17.6 | 0.06/20 e19.94 L20.9 | n0:2.8 n3:2.7 |
| mixed_min | 0.02/20 e19.98 L22.6 | 2.80/26 e23.20 L25.3 | 1.55/20 e18.45 L20.7 | 0.04/20 e19.96 L22.8 | 2.72/26 e23.28 L25.4 | 1.35/20 e18.65 L22.0 | 0.03/20 e19.97 L22.4 | n0:2.8 n3:3.3 |

## ring-transfer-clean

| arm | steady | n0 drains | tail 1 | hold | n3 drains | tail 2 | settle | half rise (min) |
|---|---|---|---|---|---|---|---|---|
| base | 0.00/20 e20.00 L20.0 | 5.65/26 e20.35 L20.4 | 0.50/20 e19.50 L19.5 | 0.00/20 e20.00 L20.0 | 5.65/26 e20.35 L20.4 | 0.50/20 e19.50 L19.5 | 0.00/20 e20.00 L20.0 | n0:0.5 n3:0.5 |
| mixed_net | 0.00/20 e20.00 L20.0 | 4.35/26 e21.65 L21.7 | 2.75/20 e17.25 L17.3 | 0.00/20 e20.00 L20.0 | 4.35/26 e21.65 L21.7 | 2.75/20 e17.25 L17.3 | 0.00/20 e20.00 L20.0 | n0:3.0 n3:3.0 |
| mixed_min | 0.00/20 e20.00 L20.0 | 4.35/26 e21.65 L21.7 | 0.50/20 e19.50 L19.5 | 0.00/20 e20.00 L20.0 | 4.35/26 e21.65 L21.7 | 0.50/20 e19.50 L19.5 | 0.00/20 e20.00 L20.0 | n0:3.0 n3:3.0 |

## one-shot (OD L1 error / RI diff to true-OD proposal, 10 seeds)

| scenario | arm | clean | noise | gain | tiny |
|---|---|---|---|---|---|
| school-north-stair-peak | base | 0.00 / 0.00 | 8.14 / 0.41 | 13.74 / 0.61 | 0.69 / 0.03 |
| school-north-stair-peak | mixed_net | 0.00 / 0.00 | 1.18 / 0.06 | 4.54 / 0.44 | 0.03 / 0.00 |
| school-north-stair-peak | mixed_min | 0.00 / 0.00 | 3.83 / 0.35 | 7.41 / 0.78 | 0.38 / 0.04 |
| school-south-stair-peak | base | 0.00 / 0.00 | 8.32 / 0.47 | 13.34 / 0.80 | 0.66 / 0.03 |
| school-south-stair-peak | mixed_net | 0.00 / 0.00 | 0.85 / 0.07 | 4.89 / 0.50 | 0.06 / 0.00 |
| school-south-stair-peak | mixed_min | 0.00 / 0.00 | 4.06 / 0.49 | 7.52 / 0.83 | 0.35 / 0.04 |
| school-north-stair-maintenance | base | 0.00 / 0.00 | 10.16 / 0.39 | 11.43 / 0.59 | 0.65 / 0.02 |
| school-north-stair-maintenance | mixed_net | 0.00 / 0.00 | 0.81 / 0.07 | 4.22 / 0.43 | 0.04 / 0.00 |
| school-north-stair-maintenance | mixed_min | 0.00 / 0.00 | 4.24 / 0.44 | 6.74 / 0.71 | 0.36 / 0.03 |
