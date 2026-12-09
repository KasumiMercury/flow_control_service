from __future__ import annotations

import argparse
import json
import os
import time
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from pathlib import Path
from typing import Any

from . import metrics
from .catalog import SCENARIOS
from .runner import simulate

_DEFAULT_OUT = "_devout/timeline"


def _silence() -> None:
    devnull = os.open(os.devnull, os.O_WRONLY)
    os.dup2(devnull, 1)


def _run_one(task: tuple[str, int, str]) -> dict[str, Any]:
    name, seed, out = task
    result = simulate(SCENARIOS[name].run_spec(seed))
    summary = metrics.run_metrics(result)
    path = Path(out) / "runs" / name / f"seed{seed}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(
            {
                "spec": repr(result.spec),
                "metrics": summary,
                "pre_start_fires": result.pre_start_fires,
                "records": result.records,
            },
            ensure_ascii=False,
            indent=1,
        ),
        encoding="utf-8",
    )
    return summary


def _execute(
    names: list[str], seed: int | None, out: Path, workers: int
) -> dict[str, list[dict[str, Any]]]:
    tasks = [
        (name, s, str(out))
        for name in names
        for s in ((seed,) if seed is not None else SCENARIOS[name].seeds)
    ]
    tasks.sort(key=lambda t: -len(SCENARIOS[t[0]].spec.devices))
    with ProcessPoolExecutor(max_workers=workers, initializer=_silence) as pool:
        results = list(pool.map(_run_one, tasks))
    runs: dict[str, list[dict[str, Any]]] = {name: [] for name in names}
    for item in results:
        runs[item["scenario"]].append(item)
    return runs


def _summary(
    names: list[str], runs: dict[str, list[dict[str, Any]]], **meta: Any
) -> dict[str, Any]:
    return {
        **meta,
        "scenarios": metrics.aggregate(
            runs,
            {name: SCENARIOS[name].references for name in names},
            {name: SCENARIOS[name].falsifies for name in names},
        ),
    }


def cmd_list(_args: argparse.Namespace) -> int:
    for name, scenario in SCENARIOS.items():
        spec = scenario.spec
        print(
            f"  {name:36s} {scenario.falsifies:6s} devices={len(spec.devices)} "
            f"policy={spec.policy.value} history={spec.history_min:g}min "
            f"noise={spec.noise} seeds={len(scenario.seeds)}"
        )
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    if args.scenario not in SCENARIOS:
        print(f"unknown timeline scenario: {args.scenario}")
        return 2
    out = Path(args.out)
    runs = _execute([args.scenario], args.seed, out, args.workers)
    for item in runs[args.scenario]:
        print(
            f"seed {item['seed']}: fires={[round(t, 2) for t in item['fire_times']]} "
            f"delay={item['detection_delay_min']} verdicts={item['verdicts']}"
        )
    row = _summary([args.scenario], runs, label="run")["scenarios"][args.scenario]
    print(json.dumps({k: v for k, v in row.items() if k != "fire_times"}, ensure_ascii=False))
    print(f"wrote {out / 'runs' / args.scenario}/")
    return 0


def cmd_run_all(args: argparse.Namespace) -> int:
    out = Path(args.out)
    names = list(SCENARIOS)
    started = time.perf_counter()
    runs = _execute(names, None, out, args.workers)
    now = datetime.now().astimezone()
    label = args.label or now.strftime("%Y%m%d-%H%M%S")
    summary = _summary(
        names,
        runs,
        label=label,
        created_at=now.isoformat(timespec="seconds"),
        wall_s=time.perf_counter() - started,
        workers=args.workers,
    )
    text = json.dumps(summary, ensure_ascii=False, indent=1)
    page = metrics.markdown(summary)
    history = out / "history" / label
    history.mkdir(parents=True, exist_ok=True)
    for directory in (out, history):
        (directory / "summary.json").write_text(text, encoding="utf-8")
        (directory / "summary.md").write_text(page, encoding="utf-8")
    print(page)
    print(f"history snapshot [{label}]: {history}")
    return 0


def _load(ref: str, out: Path) -> dict[str, Any]:
    path = out / "summary.json" if ref == "latest" else out / "history" / ref / "summary.json"
    if not path.exists() and Path(ref).exists():
        path = Path(ref)
    return json.loads(path.read_text(encoding="utf-8"))


def cmd_compare(args: argparse.Namespace) -> int:
    out = Path(args.out)
    try:
        base, against = _load(args.base, out), _load(args.against, out)
    except FileNotFoundError as error:
        print(error)
        return 2
    print("\n".join(metrics.compare(base, against)))
    return 0


def register(sub: Any) -> None:
    parser = sub.add_parser("timeline", help="時系列（複数サイクル）シナリオの実行と比較")
    commands = parser.add_subparsers(dest="timeline_command", required=True)
    workers = os.cpu_count() or 1

    p_list = commands.add_parser("list")
    p_list.set_defaults(func=cmd_list)

    p_run = commands.add_parser("run")
    p_run.add_argument("scenario")
    p_run.add_argument("--seed", type=int, default=None)
    p_run.add_argument("--out", default=_DEFAULT_OUT)
    p_run.add_argument("--workers", type=int, default=workers)
    p_run.set_defaults(func=cmd_run)

    p_all = commands.add_parser("run-all")
    p_all.add_argument("--label", default=None)
    p_all.add_argument("--out", default=_DEFAULT_OUT)
    p_all.add_argument("--workers", type=int, default=workers)
    p_all.set_defaults(func=cmd_run_all)

    p_cmp = commands.add_parser("compare")
    p_cmp.add_argument("base")
    p_cmp.add_argument("against")
    p_cmp.add_argument("--out", default=_DEFAULT_OUT)
    p_cmp.set_defaults(func=cmd_compare)
