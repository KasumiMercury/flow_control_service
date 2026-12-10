from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

RESULTS = Path(__file__).resolve().parent / "results"
OD_KEYS = ("od_total", "truth_in", "set_change", "swap", "docc")
JITTER_KEYS = (
    "probe_ri_l1",
    "probe_vs_oracle",
    "probe_oracle_ri_l1",
    "fire_ri_l1",
    "fire_oracle_ri_l1",
    "fire_proposal_changes",
)


def _mean(values) -> float | None:
    kept = [v for v in values if v is not None]
    return statistics.fmean(kept) if kept else None


def _ratio(a: float | None, b: float | None) -> float | None:
    return a / b if a is not None and b else None


def _fmt(value) -> str:
    if isinstance(value, str):
        return value
    return "-" if value is None else f"{value:.3f}"


def _table(header: list[str], rows: list[list]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(_fmt(v) for v in r) + " |" for r in rows]
    return "\n".join(lines)


def _top_pairs(group: list[dict], n: int = 3) -> str:
    total: dict[str, float] = {}
    for r in group:
        for k, v in r["swap_by_pair"].items():
            total[k] = total.get(k, 0.0) + v / len(group)
    return ", ".join(f"{k} {v:.2f}" for k, v in sorted(total.items(), key=lambda kv: -kv[1])[:n])


def _decisions(group: list[dict], kind: str) -> list:
    calls = [c for r in group for c in r["calls"] if c["kind"] == kind]
    swap, total = _mean(c["swap"] for c in calls), _mean(c["od_total"] for c in calls)
    return [
        float(len(calls)),
        _mean(float(c["pairs_changed"]) for c in calls),
        swap,
        _ratio(swap, total),
        _mean(c["revert_l1"] for c in calls),
        _mean(c["nudge_l1"] for c in calls),
        float(sum(c["revert_changed"] for c in calls)),
        float(sum(c["nudge_changed"] for c in calls)),
    ]


def main() -> None:
    label = sys.argv[1] if len(sys.argv) > 1 else "swap"
    rows = json.loads((RESULTS / f"{label}.json").read_text())
    keys = list(dict.fromkeys((r["scenario"], r["arm"]) for r in rows))
    groups = {k: [r for r in rows if (r["scenario"], r["arm"]) == k] for k in keys}
    out = [f"# {label}", "", "## OD", ""]
    out.append(
        _table(
            ["scenario", "arm", *OD_KEYS, "swap/od_total", "top swapped pairs"],
            [
                [
                    s,
                    a,
                    *(_mean(r[k] for r in g) for k in OD_KEYS),
                    _ratio(_mean(r["swap"] for r in g), _mean(r["od_total"] for r in g)),
                    _top_pairs(g),
                ]
                for (s, a), g in groups.items()
            ],
        )
    )
    header = [
        "scenario",
        "arm",
        "calls",
        "with_swap",
        "swap",
        "swap/od_total",
        "revert_l1",
        "nudge_l1",
        "revert_changed",
        "nudge_changed",
    ]
    for kind in ("probe", "fire"):
        out += ["", f"## {kind}", ""]
        out.append(
            _table(
                header,
                [
                    [s, a, *_decisions(g, kind)]
                    for (s, a), g in groups.items()
                    if any(c["kind"] == kind for r in g for c in r["calls"])
                ],
            )
        )
    out += ["", "## revert_changed calls", ""]
    for (s, a), g in groups.items():
        for r in g:
            for c in r["calls"]:
                if c["revert_changed"]:
                    toggled = {k: round(v, 2) for k, v in c["toggled"].items()}
                    out.append(
                        f"- {s} {a} seed {r['seed']} {c['kind']} t={c['t']:.1f} "
                        f"toggled={toggled} proposal={c['proposal']} "
                        f"reverted={c['reverted_proposal']}"
                    )
    out += ["", "## jitter", ""]
    out.append(
        _table(
            ["scenario", "arm", *JITTER_KEYS],
            [
                [s, a, *(_mean(r.get(k) for r in g) for k in JITTER_KEYS)]
                for (s, a), g in groups.items()
            ],
        )
    )
    (RESULTS / f"{label}.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
