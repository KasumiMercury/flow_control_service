"""キュー蓄積による統合発火シナリオ

クールタイム中でも、キューの起点アークの数が ``queue_diversity_threshold`` を超えると
統合発火する（QueueDiversityEvidence）。混雑が広がったときにクールタイムで
取りこぼさないための機構で、既存の cooldown-queued の続きに当たる。
"""

from __future__ import annotations

from datetime import timedelta

from flow_control.detection.state import (
    DetectionState,
    QueuedTrigger,
    QueuedTriggerKind,
)
from flow_control.domain import EdgeID

from ..scenario_base import DEFAULT_TIME, Scenario
from ._registry import register
from ._state_transition import (
    build_state_scenario,
    cooldown_until,
    firing_watch_states,
)

# HOT_EDGE の発火と合わせて既定の queue_diversity_threshold=3 を超える 3 アーク
_QUEUE = tuple(
    QueuedTrigger(
        kind=QueuedTriggerKind.HIGH_STAGNATION,
        first_fired_at=DEFAULT_TIME - timedelta(minutes=20),
        last_fired_at=DEFAULT_TIME - timedelta(minutes=5),
        origin_edge_id=EdgeID(edge),
    )
    for edge in ("e_j1_hallA", "e_j1_hallB", "e_j1_j2")
)


@register("queue-burst-fire")
def build() -> Scenario:
    return build_state_scenario(
        "queue-burst-fire",
        "クールタイム中でもキューの起点アークの数が閾値超過で統合発火する",
        previous_state=DetectionState(
            cooldown_until=cooldown_until(),
            trigger_queue=_QUEUE,
            arc_watch_states=firing_watch_states(),
        ),
        expect_trigger=True,
    )
