Using CPython 3.14.7
Creating virtual environment at: .venv
   Building flow-control-service @ file:///Users/mercury/ghq/github.com/pj-hoakari/tolo-virtual-monorepo/tolo-flow-control-od-pair-swap-base
      Built flow-control-service @ file:///Users/mercury/ghq/github.com/pj-hoakari/tolo-virtual-monorepo/tolo-flow-control-od-pair-swap-base
Installed 45 packages in 741ms
## ring_no_n3_before ring-transfer (n=5)
| window | mixed origin est / truth | mixed origin error | OD L1 vs truth |
|---|---|---|---|
| steady | 1.24 / 20 | 18.88 | 21.49 |
| n0 drains | 3.45 / 26 | 22.55 | 22.76 |
| tail 1 | 1.87 / 20 | 18.13 | 18.32 |
| hold | 1.00 / 20 | 19.18 | 21.41 |
| n3 drains | 6.28 / 26 | 20.71 | 27.14 |
| tail 2 | 3.06 / 20 | 17.94 | 23.64 |
| settle | 1.04 / 20 | 19.22 | 21.37 |
half rise: {'n0': [3.0, 2.5, 3.0, 3.0, 2.5], 'n3': [1.5, 0.5, 1.0, 0.5, 0.5]}
## ring_no_n3_before ring-transfer-clean (n=1)
| window | mixed origin est / truth | mixed origin error | OD L1 vs truth |
|---|---|---|---|
| steady | 0.00 / 20 | 20.00 | 20.00 |
| n0 drains | 4.35 / 26 | 21.65 | 21.65 |
| tail 1 | 0.50 / 20 | 19.50 | 19.50 |
| hold | 0.00 / 20 | 20.00 | 20.00 |
| n3 drains | 5.65 / 26 | 20.35 | 20.35 |
| tail 2 | 0.50 / 20 | 19.50 | 19.50 |
| settle | 0.00 / 20 | 20.00 | 20.00 |
half rise: {'n0': [3.0], 'n3': [0.5]}
