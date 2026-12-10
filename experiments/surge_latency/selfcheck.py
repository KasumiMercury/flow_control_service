from __future__ import annotations

import math
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from variants import recent_over_older_rate

from flow_control.detection.triggers import _slope_percent_per_min

START = datetime(2026, 1, 1, tzinfo=UTC)


def series(f):
    return tuple((START + timedelta(minutes=k / 2), f(k / 2)) for k in range(62))


growth = series(lambda m: math.exp(0.05 * m))
assert abs(recent_over_older_rate(growth) - 5.0) < 0.5, recent_over_older_rate(growth)
assert abs(_slope_percent_per_min(growth) - 5.0) < 0.5, _slope_percent_per_min(growth)
step = series(lambda m: 2.0 if m > 25.5 else 1.0)
assert abs(recent_over_older_rate(step) - 100.0 * math.log(2.0) / 15.25) < 0.1
assert recent_over_older_rate(series(lambda m: 1.0)) == 0.0
assert recent_over_older_rate(series(lambda m: 0.0 if m <= 25.5 else 3.0)) == 0.0
assert recent_over_older_rate(series(lambda m: 1.0)[-8:]) is None
print("ok")
