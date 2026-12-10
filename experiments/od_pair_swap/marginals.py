from __future__ import annotations

import sys
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "od_stability"))

import _harness as h

from flow_control.forecasting import forecaster
from flow_control.forecasting import od as od_module


def main() -> None:
    scenario, pair = sys.argv[1], sys.argv[2]
    rows: list[tuple] = []
    marginals, estimate = od_module._od_marginals, forecaster.estimate_od

    def capture_marginals(*args, **kwargs):
        production, absorption = marginals(*args, **kwargs)
        rows.append((production, absorption))
        return production, absorption

    def capture_od(*args, **kwargs):
        result = estimate(*args, **kwargs)
        od = {f"{x.origin.value}>{x.destination.value}": x.demand for x in result.od_matrix}
        rows[-1] = (*rows[-1], od)
        return result

    with (
        mock.patch.object(od_module, "_od_marginals", capture_marginals),
        mock.patch.object(forecaster, "estimate_od", capture_od),
    ):
        h.simulate(scenario, 0, "base", proposals=False)
    origin, destination = pair.split(">")
    shown = [r for r in rows if len(r) == 3][:12]
    for production, absorption, od in shown:
        p = {k.value: v for k, v in production.items()}
        a = {k.value: v for k, v in absorption.items()}
        print(
            f"prod[{origin}]={p.get(origin, 0):.2f} abs[{destination}]={a.get(destination, 0):.2f} "
            f"od[{pair}]={od.get(pair, 0):.2f}"
        )


if __name__ == "__main__":
    main()
