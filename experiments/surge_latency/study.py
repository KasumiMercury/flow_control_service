from __future__ import annotations

import argparse
import json
import os
import statistics
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from functools import cache
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

from _probe import Row, probe  # noqa: E402
from variants import VARIANTS  # noqa: E402

from devtools.timeline import metrics  # noqa: E402
from devtools.timeline.catalog import HOT_PATH, SCENARIOS  # noqa: E402


@cache
def _install(variant: str) -> None:
    VARIANTS[variant]()


def _trailing_start(rows: list[Row], key: str) -> float | None:
    start = None
    for row in reversed(rows):
        if not getattr(row, key):
            break
        start = row.t_min
    return start


def _runs(rows: list[Row], key: str) -> int:
    count, previous = 0, False
    for row in rows:
        now = getattr(row, key)
        count += now and not previous
        previous = now
    return count


def attribute(onset: float | None, fires: list[float], rows: list[Row]) -> dict[str, Any]:
    if onset is None:
        cycles: dict[str, Counter[str]] = defaultdict(Counter)
        for row in rows:
            cycles[row.edge]["rows"] += 1
            cycles[row.edge]["skipped"] += row.surge is None
            cycles[row.edge]["surge"] += row.surge_on
            cycles[row.edge]["established"] += row.established
            cycles[row.edge]["both"] += row.established and row.surge_on
        return {"cycles": {edge: dict(c) for edge, c in cycles.items()}}
    by_edge: dict[str, list[Row]] = defaultdict(list)
    for row in rows:
        if row.edge in HOT_PATH and row.t_min >= onset:
            by_edge[row.edge].append(row)
    hot = [row for edge_rows in by_edge.values() for row in edge_rows]

    def first(predicate: Any) -> float | None:
        times = [row.t_min - onset for row in hot if predicate(row)]
        return min(times) if times else None

    out: dict[str, Any] = {
        "tier": min(hot, key=lambda r: r.t_min).tier if hot else None,
        "skipped_share": sum(1 for r in hot if r.surge is None or r.current is None) / len(hot)
        if hot
        else None,
        "t_surge": first(lambda r: r.surge_on),
        "t_condition": first(lambda r: r.condition_on),
        "t_established": first(lambda r: r.established),
        "t_condition_and_surge": first(lambda r: r.condition_on and r.surge_on),
    }
    after = [t for t in fires if t >= onset]
    if not after:
        out["last"] = (
            "miss: no surge"
            if out["t_surge"] is None
            else "miss: not established"
            if out["t_established"] is None
            else "miss: never together"
        )
        out["restarts"] = max((_runs(r, "condition_on") for r in by_edge.values()), default=0)
        return out
    fire = after[0]
    fired_now = sorted(row.edge for row in rows if row.t_min == fire and row.fired)
    hot_fired = [edge for edge in fired_now if edge in by_edge]
    if not hot_fired:
        out["last"] = f"other edge {fired_now[0]}" if fired_now else "queued trigger"
        return out
    edge = hot_fired[0]
    rows_of_edge = by_edge[edge]
    last = max(i for i, row in enumerate(rows_of_edge) if row.t_min == fire and row.fired)
    seq = rows_of_edge[: last + 1]
    at_fire = seq[-1]
    surge_start = _trailing_start(seq, "surge_on")
    established_start = _trailing_start(seq, "established")
    cond_start = at_fire.watch_since_min
    before_cond = [row for row in seq if row.t_min <= cond_start]
    p90_start = _trailing_start(before_cond, "p90_on") if at_fire.p90 is not None else None
    delta_start = _trailing_start(before_cond, "delta_on")
    out.update(
        edge=edge,
        last="surge"
        if surge_start > established_start
        else "stagnation"
        if established_start > surge_start
        else "same cycle",
        surge_start=surge_start - onset,
        condition_start=cond_start - onset,
        established_start=established_start - onset,
        condition_last="delta"
        if p90_start is None or (delta_start is not None and delta_start >= p90_start)
        else "p90",
        restarts=_runs([row for row in seq if row.t_min < cond_start], "condition_on"),
    )
    return out


def _run(task: tuple[str, str, int, bool, str]) -> dict[str, Any]:
    variant, name, seed, clean, directory = task
    path = Path(directory) / variant / name / f"seed{seed}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    _install(variant)
    spec = SCENARIOS[name].run_spec(seed)
    if clean:
        spec = replace(spec, noise=None)
    result, rows = probe(spec)
    summary = metrics.run_metrics(result)
    summary["variant"] = variant
    summary["attribution"] = attribute(spec.onset_min, summary["fire_times"], rows)
    fired = [r["route_importance"] for r in result.records if r["verdict"] == "OPTIMIZED"]
    summary["first_fire_importance"] = fired[0] if fired else None
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(summary, ensure_ascii=False), encoding="utf-8")
    return summary


def _silence() -> None:
    os.dup2(os.open(os.devnull, os.O_WRONLY), 1)


def execute(
    variants: list[str], names: list[str], seeds: int, workers: int, clean: bool, cache: Path
) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for variant in variants:
        tasks = [(variant, n, s, clean, str(cache)) for n in names for s in range(seeds)]
        with ProcessPoolExecutor(max_workers=workers, initializer=_silence) as pool:
            results += list(pool.map(_run, tasks))
    return results


def _median(values: list[float]) -> str:
    return f"{statistics.median(values):.1f}" if values else "-"


def _quantile(values: list[float], share: float) -> float:
    ordered = sorted(values)
    return ordered[int(share * (len(ordered) - 1))]


def _column(att: list[dict[str, Any]], key: str) -> str:
    values = [a[key] for a in att if a[key] is not None]
    missing = len(att) - len(values)
    return _median(values) + (f" ({missing} never)" if missing else "")


def attribution_table(results: list[dict[str, Any]]) -> list[str]:
    lines = [
        (
            "| variant | scenario | runs | fire (median) | miss | surge first on | (a) first on "
            "| (a) established first | (a) and surge first together | last true at fire "
            "| (a) last part | (a) restarts before the run that fired (median) | miss reasons "
            "| skipped share |"
        ),
        "|" + "---|" * 14,
    ]
    groups: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for r in results:
        if "t_surge" in r["attribution"]:
            groups[(r["variant"], r["scenario"])].append(r)
    for (variant, name), runs in groups.items():
        att = [r["attribution"] for r in runs]
        fired = [a for a in att if not a["last"].startswith("miss")]
        missed = [a for a in att if a["last"].startswith("miss")]
        delays = [r["detection_delay_min"] for r in runs if r["detection_delay_min"] is not None]
        last = Counter(a["last"] for a in fired)
        part = Counter(a["condition_last"] for a in fired if "condition_last" in a)
        reasons = Counter(a["last"].removeprefix("miss: ") for a in missed)

        lines.append(
            "| "
            + " | ".join(
                [
                    variant,
                    name,
                    str(len(runs)),
                    _median(delays),
                    f"{len(missed)}/{len(runs)}",
                    _column(att, "t_surge"),
                    _column(att, "t_condition"),
                    _column(att, "t_established"),
                    _column(att, "t_condition_and_surge"),
                    ", ".join(f"{k} {v}" for k, v in last.most_common()) or "-",
                    ", ".join(f"{k} {v}" for k, v in part.most_common()) or "-",
                    _median([a["restarts"] for a in fired if "restarts" in a]),
                    ", ".join(f"{k} {v}" for k, v in reasons.most_common()) or "-",
                    f"{statistics.fmean(a['skipped_share'] for a in att):.2f}",
                ]
            )
            + " |"
        )
    return lines


def _dispersion(runs: list[dict[str, Any]]) -> str:
    vectors = [r["first_fire_importance"] for r in runs if r["first_fire_importance"]]
    if len(vectors) < 2:
        return "-"
    keys = {k for v in vectors for k in v}
    mean = {k: statistics.fmean(v.get(k, 0.0) for v in vectors) for k in keys}
    spread = [sum(abs(v.get(k, 0.0) - mean[k]) for k in keys) for v in vectors]
    return f"{statistics.fmean(spread):.2f} ({len(vectors)})"


def _steady_cycles(runs: list[dict[str, Any]]) -> str:
    totals: dict[str, Counter[str]] = defaultdict(Counter)
    for r in runs:
        for edge, counts in r["attribution"].get("cycles", {}).items():
            totals[edge].update(counts)
    if not totals:
        return "-"
    rows = sum(c["rows"] for c in totals.values())

    def worst(key: str) -> str:
        edge, counts = max(totals.items(), key=lambda kv: kv[1][key])
        return f"{sum(c[key] for c in totals.values())} ({edge.removeprefix('e_')} {counts[key]})"

    return (
        f"{worst('skipped')} / {worst('surge')} / {worst('established')} / {worst('both')} "
        f"of {rows}"
    )


def _delays(runs: list[dict[str, Any]]) -> list[float]:
    return [r["detection_delay_min"] for r in runs if r["detection_delay_min"] is not None]


def _delay(runs: list[dict[str, Any]]) -> str:
    delays = _delays(runs)
    if not delays:
        return "-"
    return (
        f"{statistics.median(delays):.1f} "
        f"[{_quantile(delays, 0.1):.1f}-{_quantile(delays, 0.9):.1f}]"
    )


def _miss(runs: list[dict[str, Any]]) -> str:
    return f"{len(runs) - len(_delays(runs))}/{len(runs)}"


def _refire(runs: list[dict[str, Any]]) -> str:
    refires = [v for r in runs for v in r["refire_intervals_min"]]
    return f"{min(refires):.1f} / {statistics.median(refires):.1f}" if refires else "-"


STUDY_SCENARIOS = (
    "venue-surge-ramp4",
    "venue-surge-step3",
    "venue-surge-ramp4-hist15",
    "venue-surge-ramp4-hist0",
    "venue-persist-plateau",
    "venue-persist-plateau-hist15",
    "venue-persist-plateau-hist0",
    "venue-persist-plateau-cold5",
    "venue-surge-ramp2-standing",
    "venue-surge-slow45-standing",
    "venue-persist-k1-per-report",
    "venue-steady-noise",
    "venue-steady-low-p10",
    "venue-steady-cold",
    "venue-steady-dip",
    "venue-steady-bursts",
    "venue-steady-bursts-hist15",
    "venue-standing-steady-flow",
    "venue-standing-steady-low-p10",
    "venue-standing-j1j2-steady-low-p10",
)

SUMMARY_ROWS = (
    ("standing, 4 h history: delay", "venue-persist-plateau", _delay),
    ("standing, 15 min history: delay", "venue-persist-plateau-hist15", _delay),
    ("standing, 0 min history: delay", "venue-persist-plateau-hist0", _delay),
    ("standing, onset 5 min after a cold start: delay", "venue-persist-plateau-cold5", _delay),
    ("flow only 4x/15 min, 4 h: delay", "venue-surge-ramp4", _delay),
    ("flow only 4x/15 min, 15 min history: delay", "venue-surge-ramp4-hist15", _delay),
    ("flow only 4x/15 min, 15 min history: miss", "venue-surge-ramp4-hist15", _miss),
    ("flow only 4x/15 min, 0 min history: delay", "venue-surge-ramp4-hist0", _delay),
    ("flow only 4x/15 min, 0 min history: miss", "venue-surge-ramp4-hist0", _miss),
    ("flow only 3x step: delay", "venue-surge-step3", _delay),
    ("flow only 3x step: miss", "venue-surge-step3", _miss),
    ("standing, 2x/15 min: miss", "venue-surge-ramp2-standing", _miss),
    ("standing, 4x/45 min: miss", "venue-surge-slow45-standing", _miss),
    ("waves with standing: refire min / median", "venue-persist-k1-per-report", _refire),
    ("plateau with standing: refire min / median", "venue-persist-plateau", _refire),
    ("plateau with standing: first-fire RI spread", "venue-persist-plateau", _dispersion),
)


def _paired_gain(base: list[dict[str, Any]], other: list[dict[str, Any]]) -> str:
    delays = {r["seed"]: r["detection_delay_min"] for r in base}
    gains = [
        delays[r["seed"]] - r["detection_delay_min"]
        for r in other
        if delays.get(r["seed"]) is not None and r["detection_delay_min"] is not None
    ]
    if not gains:
        return "-"
    return f"median {statistics.median(gains):.1f}, min {min(gains):.1f} ({len(gains)})"


def summary_table(results: list[dict[str, Any]]) -> list[str]:
    groups: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for r in results:
        groups[(r["scenario"], r["variant"])].append(r)
    variants = list(dict.fromkeys(r["variant"] for r in results))
    lines = [
        "| row | " + " | ".join(variants) + " |",
        "|" + "---|" * (len(variants) + 1),
    ]
    for label, name, cell in SUMMARY_ROWS:
        if (name, variants[0]) in groups:
            cells = [cell(groups[(name, v)]) for v in variants]
            lines.append(f"| {label} | " + " | ".join(cells) + " |")
    for name in (
        "venue-persist-plateau",
        "venue-persist-plateau-hist15",
        "venue-persist-plateau-hist0",
        "venue-surge-ramp4",
    ):
        if (name, variants[0]) in groups:
            cells = [_paired_gain(groups[(name, variants[0])], groups[(name, v)]) for v in variants]
            lines.append(
                f"| {name}: gain over {variants[0]} per seed | " + " | ".join(cells) + " |"
            )
    false_fires = {
        name: [sum(r["false_fires"] for r in groups[(name, v)]) for v in variants]
        for name, _ in groups
    }
    for name, counts in false_fires.items():
        if any(counts):
            lines.append(f"| false fires: {name} | " + " | ".join(map(str, counts)) + " |")
    totals = [sum(counts[i] for counts in false_fires.values()) for i in range(len(variants))]
    lines.append("| false fires: all scenarios | " + " | ".join(map(str, totals)) + " |")
    return lines


def comparison_table(results: list[dict[str, Any]]) -> list[str]:
    lines = [
        (
            "| variant | scenario | runs | false fires | delay median [p10-p90] | miss "
            "| fires/run | refire min / median | first-fire RI spread (n) "
            "| steady edge-cycles: surge skipped / surge / established / both (worst edge) |"
        ),
        "|" + "---|" * 10,
    ]
    groups: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for r in results:
        groups[(r["variant"], r["scenario"])].append(r)
    for (variant, name), runs in sorted(groups.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        onset = SCENARIOS[name].spec.onset_min
        lines.append(
            "| "
            + " | ".join(
                [
                    variant,
                    name,
                    str(len(runs)),
                    str(sum(r["false_fires"] for r in runs)),
                    _delay(runs),
                    "-" if onset is None else _miss(runs),
                    f"{statistics.fmean(len(r['fire_times']) for r in runs):.2f}",
                    _refire(runs),
                    _dispersion(runs),
                    _steady_cycles(runs),
                ]
            )
            + " |"
        )
    return lines


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--variants", default=",".join(VARIANTS))
    parser.add_argument("--scenarios", default=",".join(STUDY_SCENARIOS))
    parser.add_argument("--seeds", type=int, default=20)
    parser.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    parser.add_argument("--out", required=True)
    parser.add_argument("--clean", action="store_true")
    args = parser.parse_args()
    variants = args.variants.split(",")
    names = [n for n in args.scenarios.split(",") if not args.clean or SCENARIOS[n].spec.onset_min]
    seeds = 1 if args.clean else args.seeds
    cache = ROOT / "_devout" / "surge_latency" / ("clean" if args.clean else "noisy")
    results = execute(variants, names, seeds, args.workers, args.clean, cache)
    page = "\n".join(
        [
            f"# surge latency study: {', '.join(variants)}",
            "",
            (
                f"{seeds} seeds per scenario{', no noise' if args.clean else ''}. "
                "Times are minutes from the onset. Delay cells are median [p10-p90] over the "
                "runs that fired."
            ),
            "",
            "## Summary",
            "",
            *summary_table(results),
            "",
            "## Comparison",
            "",
            *comparison_table(results),
            "",
            "## Attribution",
            "",
            *attribution_table(results),
        ]
    )
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.with_suffix(".md").write_text(page + "\n", encoding="utf-8")
    print(page)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
