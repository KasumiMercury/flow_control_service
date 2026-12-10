from __future__ import annotations

import argparse
import json
import statistics
from itertools import pairwise
from pathlib import Path
from typing import Any

REHOLD_MIN = 85.0


def _load(out: Path, rule: str, scenario: str) -> dict[int, dict[str, Any]]:
    runs = out / rule / "runs" / scenario
    return {
        int(p.stem.removeprefix("seed")): json.loads(p.read_text(encoding="utf-8"))["metrics"]
        for p in sorted(runs.glob("seed*.json"))
    }


def _in_cooldown(fires: list[float], cooldown: float) -> list[float]:
    return [t for prev, t in pairwise(fires) if t - prev < cooldown]


def _persisting(fires: list[float], cooldown: float) -> int:
    return sum(
        1
        for i, t in enumerate(fires)
        if i > 0
        and t - fires[i - 1] < cooldown
        and any(t - earlier >= cooldown for earlier in fires[:i])
    )


def _north_response(m: dict[str, Any]) -> float | None:
    for t, edges in zip(m["fire_times"], m["fired_edges"], strict=True):
        if t >= REHOLD_MIN and any(e.startswith("e_north_stairs") for e in edges):
            return t - REHOLD_MIN
    return None


def _nearest(a: list[float], b: list[float]) -> list[float]:
    return [min((abs(x - y) for y in b), default=float("inf")) for x in a]


def _fmt(values: list[float]) -> str:
    if not values:
        return "-"
    return f"{statistics.median(values):.1f} [{min(values):.1f}-{max(values):.1f}]"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="_devout/diversity_refire")
    parser.add_argument("--rule", action="append", required=True)
    parser.add_argument("--scenario", action="append", required=True)
    parser.add_argument("--cooldown", type=float, default=60.0)
    args = parser.parse_args()
    out = Path(args.out)
    print(
        "| rule | scenario | fires/run | in-cooldown | persisting | "
        "rehold response min | mismatch vs k1 (count, sum, max min) |"
    )
    print("| --- | --- | --- | --- | --- | --- | --- |")
    for rule in args.rule:
        for scenario in args.scenario:
            runs = _load(out, rule, scenario)
            if not runs:
                continue
            fires = {seed: m["fire_times"] for seed, m in runs.items()}
            response = [r for m in runs.values() if (r := _north_response(m)) is not None]
            mismatch = "-"
            if "-k1-" not in scenario and "-k" in scenario:
                base = _load(out, rule, scenario.rsplit("-k", 1)[0] + "-k1-per-report")
                gaps: list[float] = []
                for seed, own in fires.items():
                    ref = base[seed]["fire_times"]
                    gaps += [g for g in _nearest(own, ref) + _nearest(ref, own) if g > 1.0]
                finite = [g for g in gaps if g != float("inf")]
                mismatch = f"{len(gaps)}, {sum(finite):.1f}, {max(finite, default=0.0):.1f}" + (
                    f", {len(gaps) - len(finite)} unmatched" if len(finite) < len(gaps) else ""
                )
            print(
                f"| {rule} | {scenario} | {statistics.mean(len(f) for f in fires.values()):.1f} "
                f"| {sum(len(_in_cooldown(f, args.cooldown)) for f in fires.values())} "
                f"| {sum(_persisting(f, args.cooldown) for f in fires.values())} "
                f"| {_fmt(response)} (n={len(response)}) | {mismatch} |"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
