from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = "e_hallA_j2:B_TO_A"


def main() -> None:
    rows = json.loads((HERE / f"{sys.argv[1]}.json").read_text())
    arm = sys.argv[2] if len(sys.argv) > 2 else "base"
    off = {(r["scenario"], r["seed"]): r for r in rows if r["arm"] == "off"}
    for r in rows:
        if r["arm"] != arm or not r["scenario"].startswith("venue"):
            continue
        ref = off.get((r["scenario"], r["seed"]))
        print(f"## {r['scenario']} seed {r['seed']}")
        for i, (t, ri) in enumerate(zip(r["fire_t"], r["fire_ri"], strict=True)):
            calls = [c for c in r["calls"] if c["tag"] == "est" and abs(c["t"] - t) < 0.5]
            base = ref["fire_ri"][i].get(KEY, 0.0) if ref and ref["fire_t"] == r["fire_t"] else None
            print(f"t={t} {KEY}={ri.get(KEY, 0.0):.2f} off={base} calls={len(calls)}")
            for c in calls[:1]:
                print(f"  triggered={c['triggered']}")
                for s in c["sets"]:
                    why = "; ".join(
                        f"{'>'.join(p['edges'])}:{p['why']}={p['assigned']:.1f}" for p in s["paths"]
                    )
                    print(
                        f"  origin={s['origin']} f={s['f_origin']:.1f} obs={s['obs_origin']:.1f} | {why}"
                    )


if __name__ == "__main__":
    main()
