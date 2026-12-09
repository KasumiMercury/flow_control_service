from __future__ import annotations

import argparse
import json
import os
import sys
import time
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from devtools.timeline import cli, metrics  # noqa: E402
from devtools.timeline.catalog import SCENARIOS  # noqa: E402
from flow_control.detection import triggers  # noqa: E402
from flow_control.detection.config import ResolvedConfig  # noqa: E402
from flow_control.detection.state import DetectionState, QueuedTrigger  # noqa: E402
from flow_control.domain import EdgeID  # noqa: E402

Rule = Callable[[tuple[QueuedTrigger, ...], DetectionState, datetime, ResolvedConfig], set[EdgeID]]
_recent_fire: Rule = triggers._diverse_queue_edges


def _every_route(
    queue: tuple[QueuedTrigger, ...], _s: DetectionState, _t: datetime, _c: ResolvedConfig
) -> set[EdgeID]:
    return triggers._distinct_queue_edges(queue)


def _outside_cooldown_start(
    queue: tuple[QueuedTrigger, ...],
    state: DetectionState,
    _t: datetime,
    config: ResolvedConfig,
) -> set[EdgeID]:
    assert state.cooldown_until is not None
    start = state.cooldown_until - timedelta(minutes=config.cooldown_duration_min)
    return {
        edge_id
        for edge_id in triggers._distinct_queue_edges(queue)
        if (entry := state.retrigger_entry_of(edge_id)) is None
        or entry.last_fired_at is None
        or entry.last_fired_at < start
    }


def _no_route(
    _q: tuple[QueuedTrigger, ...], _s: DetectionState, _t: datetime, _c: ResolvedConfig
) -> set[EdgeID]:
    return set()


RULES: dict[str, Rule] = {
    "every-route": _every_route,
    "outside-cooldown-start": _outside_cooldown_start,
    "recent-fire": _recent_fire,
    "removed": _no_route,
}


def _install(rule: str) -> None:
    cli._silence()
    triggers._diverse_queue_edges = RULES[rule]


def _run(task: tuple[str, int, str]) -> dict[str, Any]:
    name, seed, out = task
    path = Path(out) / "runs" / name / f"seed{seed}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))["metrics"]
    return cli._run_one(task)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("rule", choices=list(RULES))
    parser.add_argument("--prefix", action="append", required=True)
    parser.add_argument("--out", default="_devout/diversity_refire")
    parser.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    args = parser.parse_args()
    names = [n for n in SCENARIOS if any(n.startswith(p) for p in args.prefix)]
    out = Path(args.out) / args.rule
    tasks = [(name, seed, str(out)) for name in names for seed in SCENARIOS[name].seeds]
    tasks.sort(key=lambda t: -len(SCENARIOS[t[0]].spec.devices))
    started = time.perf_counter()
    with ProcessPoolExecutor(args.workers, initializer=_install, initargs=(args.rule,)) as pool:
        results = list(pool.map(_run, tasks))
    runs: dict[str, list[dict[str, Any]]] = {name: [] for name in names}
    for item in results:
        runs[item["scenario"]].append(item)
    summary = cli._summary(
        names,
        runs,
        label=args.rule,
        created_at=datetime.now().astimezone().isoformat(timespec="seconds"),
        wall_s=time.perf_counter() - started,
        workers=args.workers,
    )
    page = metrics.markdown(summary)
    (out / "summary.md").write_text(page, encoding="utf-8")
    print(page)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
