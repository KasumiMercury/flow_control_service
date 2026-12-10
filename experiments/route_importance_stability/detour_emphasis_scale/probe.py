from __future__ import annotations

import json
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from dataclasses import replace
from itertools import pairwise
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "od_stability"))

import _harness as h

from devtools.timeline import catalog
from flow_control.domain import element_state as es
from flow_control.domain.observations import ConfidenceFlag
from flow_control.optimization import optimizer, postprocess
from flow_control.optimization.postprocess import DetourEmphasis
from flow_control.service import handler

OUT = Path(__file__).resolve().parent
STEADY = {"venue-steady-noise", "school-steady-noise"}


def _window_flows(ctx, real):
    def flows(observations, active_edge_ids):
        out = real(observations, active_edge_ids)
        graph, history = ctx["graph"], ctx["hist"]
        lines = {
            af.edge_id
            for af in observations.arc_flows
            if af.confidence_flag != ConfidenceFlag.INVALID and af.edge_id in active_edge_ids
        }
        for edge in graph.enabled_edges():
            if edge.edge_id not in lines:
                continue
            window = history.window_series_of(edge.edge_id)
            line = es._line(
                edge,
                observations,
                window.flow_samples if window is not None else (),
                observations.observed_at,
                es.DEFAULT_SURGE_WINDOW_MINUTE,
            )
            out[edge.edge_id] = statistics.fmean(v for _, v in line)
        return out

    return flows


def _edge_flow(arc_model, solution, edge_id):
    return sum(solution.flow.get(a.key, 0.0) for a in arc_model.arcs_of_edge.get(edge_id, ()))


def _diagnose(arc_model, detour_result, observed, solution, adopted, triggered, out):
    edge_by_id = {e.edge_id: e for e in arc_model.active_edges}
    trigger_set = triggered | frozenset(ds.origin_edge for ds in detour_result.detour_sets)
    sets = []
    for ds in detour_result.detour_sets:
        paths = []
        for path in ds.paths:
            if path.contains_trigger:
                reason = "direct"
            elif ds.origin_edge not in edge_by_id:
                reason = "origin_inactive"
            elif hits := [e.value for e in path.edge_ids if e in trigger_set]:
                reason = "trigger:" + ",".join(hits)
            else:
                arcs = postprocess._walk_path_arcs(arc_model, edge_by_id, ds.endpoint_pair, path)
                if arcs is None:
                    reason = "inactive_edge"
                elif any(adopted.get(a.key, 0) != 1 for a in arcs):
                    reason = "direction"
                else:
                    residual = min(
                        max(
                            0.0,
                            postprocess._effective_capacity(edge_by_id[a.edge_id])
                            - _edge_flow(arc_model, solution, a.edge_id),
                        )
                        for a in arcs
                    )
                    reason = "candidate" if residual > 0.0 else "residual0"
            assigned = sum(x for o, p, x in out.assigned_paths if o == ds.origin_edge and p == path)
            paths.append(
                {"edges": [e.value for e in path.edge_ids], "why": reason, "assigned": assigned}
            )
        sets.append(
            {
                "origin": ds.origin_edge.value,
                "f_origin": _edge_flow(arc_model, solution, ds.origin_edge),
                "obs_origin": observed.get(ds.origin_edge, 0.0),
                "paths": paths,
            }
        )
    return sets


def _task(job):
    scenario, arm, seed = job
    parts = set(arm.split("+"))
    spec = catalog.SCENARIOS[scenario].run_spec(seed)
    ctx: dict = {}
    calls: list[dict] = []
    real_emph = optimizer.compute_detour_emphasis
    real_flows = optimizer._observed_edge_flows

    def tracking(real, rescale):
        def wrapped(graph, observations, forecast, detour, history, *args, **kwargs):
            truth = sum(h.truth_od(spec, h.minute_of(observations)).values())
            total = sum(od.demand for od in forecast.od_matrix)
            tag = "oracle" if abs(total - truth) < 1e-6 * max(1.0, truth) else "est"
            if rescale and tag == "est" and total > 0.0:
                forecast = replace(
                    forecast,
                    od_matrix=tuple(
                        replace(od, demand=od.demand * truth / total) for od in forecast.od_matrix
                    ),
                )
            ctx.update(graph=graph, hist=history, tag=tag, od_total=total, truth=truth)
            ctx["t"] = h.minute_of(observations)
            return real(graph, observations, forecast, detour, history, *args, **kwargs)

        return wrapped

    def emphasis(arc_model, detour_result, observed, solution, weight, **kw):
        observed = dict(observed)
        if "fstar" in parts:
            observed = {}
        if "glob" in parts:
            obs_sum = sum(observed.values())
            f_sum = sum(_edge_flow(arc_model, solution, e) for e in observed)
            scale = f_sum / obs_sum if obs_sum > 0.0 else 1.0
            observed = {e: v * scale for e, v in observed.items()}
        out = real_emph(arc_model, detour_result, observed, solution, weight, **kw)
        max_f = max(
            (_edge_flow(arc_model, solution, e.edge_id) for e in arc_model.active_edges),
            default=0.0,
        )
        calls.append(
            {
                "t": ctx.get("t"),
                "tag": ctx.get("tag"),
                "od_total": ctx.get("od_total"),
                "truth": ctx.get("truth"),
                "max_f": max_f,
                "bonus_max": max(out.arc_bonus.values(), default=0.0),
                "triggered": sorted(e.value for e in kw.get("triggered_edges", ())),
                "sets": _diagnose(
                    arc_model,
                    detour_result,
                    observed,
                    solution,
                    kw["adopted_direction"],
                    kw.get("triggered_edges", frozenset()),
                    out,
                ),
            }
        )
        return DetourEmphasis() if "off" in parts else out

    with ExitStack() as stack:
        rescale = "odtot" in parts
        stack.enter_context(mock.patch.object(h, "optimize", tracking(h.optimize, rescale)))
        stack.enter_context(
            mock.patch.object(handler, "optimize", tracking(handler.optimize, False))
        )
        stack.enter_context(mock.patch.object(optimizer, "compute_detour_emphasis", emphasis))
        if "win" in parts:
            stack.enter_context(
                mock.patch.object(optimizer, "_observed_edge_flows", _window_flows(ctx, real_flows))
            )
        run = h.simulate(scenario, seed, "base", proposals=scenario in STEADY)
    metrics = h.run_metrics(run)
    fires = [c for c in run.cycles if c.fire_ri is not None]
    return {
        "scenario": scenario,
        "arm": arm,
        "seed": seed,
        "fire_times": run.fires,
        "probe_ri_l1": metrics["probe_ri_l1"],
        "oracle_ri_l1": metrics["oracle_all_ri_l1"],
        "fire_ri_l1": metrics["fire_ri_l1"],
        "fire_oracle_ri_l1": h._mean(
            h.l1(a.fire_oracle_all, b.fire_oracle_all) for a, b in pairwise(fires)
        ),
        "probe_ri": [c.probe_ri for c in run.cycles if c.probe_ri is not None],
        "fire_ri": [c.fire_ri for c in fires],
        "fire_t": [c.t_min for c in fires],
        "calls": calls,
    }


def main() -> None:
    seeds = int(sys.argv[1])
    arms = sys.argv[2].split(",")
    scenarios = sys.argv[3].split(",")
    label = sys.argv[4]
    workers = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    jobs = [(s, a, k) for s in scenarios for a in arms for k in range(seeds)]
    with ProcessPoolExecutor(max_workers=workers, initializer=h._silence_solver) as pool:
        rows = list(pool.map(_task, jobs))
    (OUT / f"{label}.json").write_text(json.dumps(rows))


if __name__ == "__main__":
    main()
