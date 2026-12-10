from dataclasses import replace

from devtools.timeline import metrics
from devtools.timeline.catalog import SCENARIOS, VENUE_ANCHORS
from devtools.timeline.runner import simulate
from devtools.timeline.spec import CyclePolicy, Shape, split_devices

SHORT = replace(
    SCENARIOS["venue-surge-ramp4"].spec, history_min=0.0, duration_min=5.0, onset_min=2.0, seed=3
)


def _without_wall(values: dict[str, object]) -> dict[str, object]:
    return {key: value for key, value in values.items() if key != "wall_s"}


def test_same_spec_and_seed_give_identical_metrics() -> None:
    first, second = simulate(SHORT), simulate(SHORT)

    assert first.records == second.records
    assert _without_wall(metrics.run_metrics(first)) == _without_wall(metrics.run_metrics(second))


def test_per_report_cycles_scale_with_device_count() -> None:
    one = simulate(replace(SHORT, devices=split_devices(VENUE_ANCHORS, 1)))
    four = simulate(replace(SHORT, devices=split_devices(VENUE_ANCHORS, 4, staggered=False)))
    fixed = simulate(
        replace(
            SHORT,
            devices=split_devices(VENUE_ANCHORS, 4),
            policy=CyclePolicy.FIXED_INTERVAL,
            interval_s=30.0,
        )
    )

    assert len(one.records) > 0
    assert len(four.records) == 4 * len(one.records)
    assert len(fixed.records) == len(one.records)


def test_burst_repeats_from_its_onset_and_a_zero_period_bursts_once() -> None:
    bursts = Shape("burst", 3.0, -10.0, 3.0, 15.0)
    dip = Shape("burst", 0.3, 30.0, 10.0)

    assert [bursts.at(m) for m in (-11.0, -10.0, -7.5, -7.0, 5.0, 8.0)] == [1, 3, 3, 1, 3, 1]
    assert [dip.at(m) for m in (29.0, 30.0, 39.5, 40.0, 70.0)] == [1, 0.3, 0.3, 1, 1]


def test_cooldown_skip_explains_itself_only_when_nothing_is_queued() -> None:
    skip = {"verdict": "SKIPPED_COOLDOWN", "evidences": [], "warnings": []}
    assert metrics.explains_itself({**skip, "queue": 0})
    assert not metrics.explains_itself({**skip, "queue": 2})
