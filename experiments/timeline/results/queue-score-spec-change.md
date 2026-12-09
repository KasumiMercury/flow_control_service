# クールタイム中のキューのスコアによる即時の発火を削除する仕様の変更案

hoakari-root へ当てる変更の文面をまとめる。
測定の結果は `queue-score-candidates.md`、カタログ全体の結果は `queue-score.md` にある。
tolo-flow-control の `docs/` は hoakari-root から自動で写すので、ここでは変えない。
hoakari-root へ当てた最終の文面は ADR-0143 と仕様の変更にある。§2 と §5 の文面とは一部異なる（§9.2.1 に計時のやり直しと $M + \delta$ の間隔を書き、§9.4 からはそれを参照する）。

## 1. 変更の要約

- クールタイム中にキューのスコアの合計がしきい値を超えると即時に発火する規則を削除する。
- 削除するもの：発火ごとのスコア、`QueuedTrigger.accumulated_score`、`ResolvedConfig.queue_score_threshold`、根拠の種類 `QUEUE_SCORE`。
- 残すもの：多様性の条件（キューの起点のルートが `queue_diversity_threshold` を超える数になると即時に発火する）、クールタイムが明けた後のまとめた発火、鮮度ガード。
- 新しい設定はない。設定が 1 つ減る。
- `retrigger_reset_quiet_cycles` と `max_consecutive_skips` は変えない。
- 停滞警戒の計時を組合せ発火が成り立ったサイクル（キューに積むだけのときを含む）でやり直すことを、数理 v0 §9.2.1 とモジュール設計 v0 に書き足す。実装はこのとおりに動いているが、仕様には書かれていなかった。

## 2. ADR-0143 の草案

`adr/0143-remove-the-immediate-fire-by-the-queue-score-sum-during-the-cooldown.md` として置く。

````markdown
# ADR-0143: クールタイム中にキューのスコアの合計で即時に発火する規則を削除する

## Status

- [x] Draft
- [ ] Proposed
- [ ] Approved
- [ ] Rejected
- [ ] Deprecated
- [ ] Superseded

## Context

Flow Control は、提案を出した後のクールタイム（既定 60 分）の間に組合せ発火の条件がそろうと、発火をキューに積む。
キューに積んだ発火は、次のどちらかを満たすと、クールタイムの途中でも即時の発火になる。

- スコアの条件：キューのスコアの合計が `queue_score_threshold`（Observation が送る既定 80。ADR-0133）を超える。
  スコアは発火 1 回ごとに足す。停滞プロキシ ÷ P90 と、流量の傾き ÷ 急増の閾値の大きいほうで、発火したときは 1 以上である。
- 多様性の条件：キューに積んだ発火の起点のルートの数が `queue_diversity_threshold`（既定 3）を超える。

どちらも満たさなければ、クールタイムが明けた後の最初のリクエストで、キューの発火を一つにまとめて発火する（鮮度ガード付き）。

スコアの条件は、悪化がはっきりしたときにだけ、クールタイムの途中で発火し直すために置いた。
ADR-0133 は、条件が続くとスコアが観測サイクルごとに 1 以上足されるとみて、既定を 80 とした。

Flow Control は、Observation が観測サイクルを回すたびにリクエストを受ける。
観測サイクルの時刻は、同じ人の流れでも、端末の台数と報告の送り方で変わる。
発火の時刻は、端末の台数と送り方によらず、人の流れだけで決まる必要がある。

実装を観測サイクルの時刻どおりに呼ぶシミュレーションで、次のことを確かめた。

- 停滞警戒の計時は、発火したとき（キューに積んだときを含む）にやり直す。
  このため、条件が続いても、同じルートの発火は観測サイクルごとではなく、継続時間（既定 5 分）とその後の次のサイクルまでの間隔の和ごとに起きる。
  その間隔は、端末 1 台が 30 秒ごとに報告すると 5.5 分、4 台が同じ時刻に報告すると 5.0 分、4 台がずらして報告すると 5.125 分だった。
  スコアが観測サイクルごとに足されるという前提は成り立たない。
- 条件が続く場面での発火 1 回のスコアは 2〜15 だった。P90 は続いている混雑を含む履歴から作るので、条件が続くと上がる。
- 合計が 80 を超えたのは、流量が毎分 6% で 2 時間増え続ける場面だけだった。
  そこでは、提案からクールタイムを破るまでが端末 1 台で 30.0〜38.5 分、4 台で 26.9〜39.5 分だった。同じ人の流れでも、その時刻は端末の台数と送り方で変わった。
- 流量が 5 分で 3 倍になる悪化では、合計は 80 を超えなかった。
  悪化から次の発火まで 38.5〜43.0 分かかり、発火はクールタイムが明けてからだった。
  スコアの条件は、はっきりした悪化を捉えていない。

## Options

場面ごとに 10 回ずつ、端末 1 台が 30 秒ごとに報告する場合と、端末 4 台の 4 通りの送り方（ずらして報告ごと、同じ時刻に報告ごと、30 秒ごと、15 秒ごと）を比べた。
スコアの条件だけを見るため、多様性の条件は外した。
送り方によるずれは、増え続ける場面で最初の提案の時刻が端末 1 台の場合と 1 分以内でそろった回について、提案から次の発火までの時間から、端末 1 台の場合の同じ時間を引いた値である。
C は端末 1 台と、4 台が同じ時刻に報告する場合だけを測った。

| 案 | 増え続ける場面：提案から次の発火まで（分。端末 1 台） | 同：送り方によるずれ（分） | 3 倍の悪化から次の発火まで（分） | 緩い増加でクールタイムを破った回 | 設定 |
|---|---|---|---|---|---|
| A. 今のまま（スコアの合計、しきい値 80） | 35.5（30.0〜38.5） | −3.12〜+2.75 | 40.2（38.5〜43.0） | 0 | 変わらない |
| B. スコアに前回からの経過時間（分）を掛けて足す（しきい値 440 スコア・分） | 30.5（27.5〜36.0） | −5.25〜+2.50 | 40.2（38.5〜43.0） | 0 | しきい値の単位が変わる |
| C. スコアから 1 を引いて経過時間を掛けて足す（しきい値はクールタイムの長さ） | 9.0（8.0〜12.0） | +1.00〜+2.50 | 10.0。ただし 10 回中 6 回は悪化の前に発火した | 10 回中 10 回 | しきい値をなくせる |
| D. スコアの条件を削除する | 60（クールタイムの明け） | 0 | 40.2（38.5〜43.0） | 0 | しきい値をなくす |

- A は、発火の間隔が送り方で 0.5 分変わると、しきい値を超えるまでに足す回数が同じでも時刻がずれる。
- B は、スコアを時間で積むので、サイクルの間隔にはよらない。
  しかし、4 台が同じ時刻に報告すると、Observation は報告ごとに観測サイクルを回し、同じ時刻のサイクルが 4 つ続く。
  経過時間を受け取るのはそのうち最初のサイクルだけで、その観測には 4 台のうち 1 台の新しい報告しか入っていない。
  このため、測った実装では、提案の 10 分後のスコアの合計は端末 1 台の場合の 0.85 倍（中央値）になり、提案から次の発火までが 1.5 分（中央値）長くなった。
  ずらして報告する場合と 30 秒ごとに回す場合は、スコアの合計の比が 1 に近かったが、ずれは同じように大きかった。
  また、条件が続く間は停滞警戒の計時を続け、発火したときだけやり直すように Detection の 2 か所を変える必要がある。
  しきい値の単位がスコア・分に変わるので、古い Observation の 80 を取り違えないよう、新しい項目も要る。
- C は、スコアが 1 を少し超えるだけでも足されるので、条件が続く場面で数分ごとに発火した。
  3 倍の悪化には 10 分で応じたが、悪化の前にも発火し、緩い増加でもクールタイムを破った。
- D は、条件が続く間の発火の時刻を、ルートごとの最初の発火の時刻だけで決める。
  多様性の条件を外した場面では、次の発火はいつもクールタイムが明けた後の最初のサイクルなので、提案から次の発火までの時間は送り方で観測サイクルの間隔 1 つ分までしか変わらない。測った送り方ではどれも同じだった。

30 秒ごとに回す送り方は、ADR-0142（Proposed）で観測サイクルをイベントごとに 30 秒に 1 回までにした場合にあたる。
この送り方でも、送り方によるずれは A で −2.00〜+0.50 分、B で −5.00〜+2.50 分あり、D では 0 だった。

## Decision

- クールタイム中にキューのスコアの合計で即時に発火する規則を削除する。
- 発火ごとのスコア、キューのスコアの合計（`QueuedTrigger.accumulated_score`）、`queue_score_threshold`、根拠の種類 `QUEUE_SCORE` をなくす。
  proto では欄の番号と名前を予約する。
- 多様性の条件、クールタイムが明けた後のまとめた発火、鮮度ガードは変えない。

## Rationale

端末の台数と送り方によらず同じ人の流れで同じ時刻に発火することと、設定を増やさないことを優先した。
D はどちらも満たし、設定を 1 つ減らす。
A は、提案から次の発火までの時間が送り方で最大 3 分ほど変わった。
B は、測った実装では最大 5 分ほど変わった。経過時間の付け方を変えればずれが減る可能性はあるが、試していない。
どの付け方でも、B には単位の変わるしきい値が残り、停滞警戒の計時の扱いを Detection の 2 か所で変える必要がある。
C は、条件が続くだけの場面でもクールタイムを破った。
3 倍の悪化に応じたのは C だけで、その C も悪化の前に発火した。

D で失うのは、条件が 3 つ以下のルートで増え続ける場面で、クールタイムを破る発火である。
その場面でも、発火はクールタイムが明けたときに起きる（A より約 25 分遅い）。
4 つ以上のルートで条件が続く場面では、多様性の条件で発火し、A と D の結果は同じだった。
増え続ける混雑に早く応える必要がある運用では、クールタイムを短くする（下限 10 分）。

## Consequences

- Flow Control は `queue_score_threshold` を読まなくなる。古い Observation がこの項目を送っても無視する。
  古い Flow Control は、この項目がないリクエストを受け付けない。Flow Control を先に入れ替え、Observation を後にする。
- Observation は `queue_score_threshold` を送らなくなる。保存した検知状態の `accumulated_score` は、読み込むときに捨てる。
- クールタイム中の即時の発火は、多様性の条件だけになる。
  4 つ以上のルートで条件が続くと、条件が続く間、約 5 分ごとに発火し直す。
  その間隔は送り方で 5.0〜5.5 分と変わるので、発火の時刻も送り方で変わる。流量が増え続ける場面の 140 分で、端末 1 台では 17 回、4 台が同じ時刻に報告すると 18〜19 回発火した。
  この挙動は本決定の前からあり、本決定では変えない。
- ADR-0133 のうち、`queue_score_threshold` の既定を 80 とする決定は効力を失う。急増の閾値の既定を 5%/分とする決定は有効である。

## Links

- spec-base/service/flow_control.md
- spec-base/context/flow_control.md
- adr/0133-default-surge-threshold-is-five-percent-per-minute-and-queue-score-threshold-is-eighty.md
- adr/0142-observation-cycles-are-serialized-per-event-and-coalesced-to-one-per-thirty-seconds.md

## Date

2026-12-09
````

## 3. ADR-0133 と ADR の一覧

`adr/0133-default-surge-threshold-is-five-percent-per-minute-and-queue-score-threshold-is-eighty.md` の Status を次に替える。

```markdown
- [x] Draft
- [x] Proposed
- [x] Approved
- [ ] Rejected
- [ ] Deprecated
- [x] Superseded

> 一部変更。ADR-0143 がキューのスコアの条件を削除し、`queue_score_threshold` の既定を 80 とする決定は効力を失った。急増の閾値の既定を 5%/分とする決定は有効
```

`adr/README.md` の一覧の末尾に足す。

```markdown
| [0143](0143-remove-the-immediate-fire-by-the-queue-score-sum-during-the-cooldown.md) | クールタイム中にキューのスコアの合計で即時に発火する規則を削除する | 2026-12-09 |
```

`adr/README.md` の置換・一部変更の関係の表に、番号の順で足す。

```markdown
| [0133](0133-default-surge-threshold-is-five-percent-per-minute-and-queue-score-threshold-is-eighty.md) | 一部変更 | 0143（キューのスコアの条件を削除し、`queue_score_threshold` の既定を 80 とする決定を取り消す。急増の閾値の既定を 5%/分とする決定は有効） |
```

## 4. 要件 v0 §4.3（`design/flow_control/flow_control_requirements_v0.md`）

次の 5 行を置き換える。

```markdown
- キューイング：クールタイム中のトリガー事象はキューに蓄積し、次回リクエストで外部が検知状態として渡す。
  - 同一ルートで多重トリガー発火時は、キュー内スコアを加算する。
  - キュー内スコアの定義：発火 1 回ごとの正規化超過率を加算する（数理 v0 §9.4。発火時はいずれも 1 以上）。
    組合せ発火では停滞系（停滞プロキシ ÷ P90。縮退時は正規化差分 ÷ β）と需要系（傾き ÷ 急増閾値）の最大値とする。
    パンクのキュー内スコアは §4.1(d) の再定義に合わせて実装フェーズで確定する。
  - スコア超過、または対象ルートの多様性しきい値（異なるルートで N 箇所以上発火）超過時は、クールタイム中でも即時トリガー扱いとする。
```

置き換えた後は次のとおりである。

```markdown
- キューイング：クールタイム中のトリガー事象はキューに蓄積し、次回リクエストで外部が検知状態として渡す。
  - 同一ルートで多重トリガー発火時は、キューの事象を 1 件のまま、最後の発火時刻を更新する。
  - キューの起点のルートの数が多様性しきい値 N を超える（異なるルートで N + 1 箇所以上発火した）ときは、クールタイム中でも即時トリガー扱いとする（数理 v0 §9.4）。
  - キューの事象の数やスコアの合計では、クールタイム中に即時トリガー扱いとしない。
    同じ人の流れで、端末の台数と報告の送り方によらず同じ時刻に発火させるためである（ADR-0143）。
```

## 5. 数理 v0 §9.2.1 と §9.4（`design/flow_control/flow_control_math_approach_v0.md`）

§9.2.1 の次の行の後に一文を足す。

```markdown
最後に成り立つと判定してから M 分を超えて途切れたときは、計時をやり直す。途切れる前の成立は続いていた根拠として古すぎるからである。
```

足す一文は次のとおりである。

```markdown
組合せ発火（§9.2.3）が成り立ったサイクルでも、計時をやり直す。クールタイム中で発火をキューに積むだけのときも同じである。
```

§9.4 の見出しの後の本文をすべて置き換える。

```markdown
### 9.4 クールタイム・キュー

クールタイム終了予定時刻を $T_\text{cool}^\text{end}$ とする。
リクエスト到着時刻 $t_\text{now}$ が $t_\text{now} < T_\text{cool}^\text{end}$ にあるとき、新たなトリガーは `trigger_queue` に蓄積される。
同一ルートで多重発火した場合は、キューの事象を 1 件のまま `last_fired_at` を更新する。

多様性条件：$|\{ \text{origin\_edge\_id of } q : q \in Q \}| > N_\text{div}^\text{thresh}$

多様性条件を満たすと、クールタイム中でも即時発火する。
キューの事象の数とスコアの合計は、即時発火の条件にしない（ADR-0143）。

停滞警戒の計時は、発火したとき（キューに積んだときを含む）にやり直す（§9.2.1）。
このため、条件が続いても、同一ルートの発火は観測サイクルごとではなく、およそ継続時間 $M$ ごとに起きる。
正確には $M + \delta$ ごとで、$\delta$ は計時をやり直した後の最初の観測サイクルまでの間隔である。
$\delta$ は端末の台数と報告の送り方で変わるので、発火の回数を数える条件は、同じ人の流れでも端末の構成で発火の時刻を変える。

多様性条件は、ルートごとの最初の発火の時刻だけで決まる。
クールタイムの開始を $t_0$、ルート $e$ がクールタイム中に最初に発火した時刻を $h_e$（発火しなければ $\infty$）とすると、即時発火の時刻は $\{h_e\}$ の小さいほうから $N_\text{div}^\text{thresh}+1$ 番目の値 $h_{(N_\text{div}^\text{thresh}+1)}$ である。
観測サイクルの時刻の列を $\Pi$、$\Pi'$ とし、それぞれのもとでの $h_e$ を $h_e^\Pi$、$h_e^{\Pi'}$ とすると、

$$
\left| h^\Pi_{(N+1)} - h^{\Pi'}_{(N+1)} \right| \le \max_e \left| h_e^\Pi - h_e^{\Pi'} \right|
$$

が成り立つ（順序統計量は各成分の最大のずれを超えて動かない）。
発火の回数、同一ルートの再発火、観測サイクルの追加は、$h_e$ を変えない限り即時発火の時刻を変えない。
```

## 6. 外部連携 v0（`design/flow_control/flow_control_external_integration_v0.md`）

§3.2.10 の次の 2 行を置き換える。

```markdown
  - `cooldown_duration_min`、`warmup_duration_min`、`retrigger_warning_threshold`、`retrigger_reset_quiet_cycles`、`queue_score_threshold`、`queue_diversity_threshold`
  - `queue_score_threshold` は既定 80。クールタイム中のキューのスコアは観測サイクルごとに 1 以上足されるので、サイクルの間隔を踏まえて決める（数理 v0 §9.4、ADR-0133）
```

置き換えた後は次のとおりである。

```markdown
  - `cooldown_duration_min`、`warmup_duration_min`、`retrigger_warning_threshold`、`retrigger_reset_quiet_cycles`、`queue_diversity_threshold`
  - `queue_diversity_threshold` は既定 3（ルートの数）。キューの起点のルートの数がこれを超えると、クールタイム中でも即時に発火する。キューのスコアのしきい値（旧 `queue_score_threshold`）は削除した（数理 v0 §9.4、ADR-0143）
```

§4.2.5 の `trigger_evidences` の行の末尾を置き換える。

```markdown
`source` は `SURGE` / `HIGH_STAGNATION` / `PUNCTURE`（前処理 P）／ `DANGER` / `QUEUE_SCORE` / `QUEUE_DIVERSITY`
```

置き換えた後は次のとおりである。

```markdown
`source` は `SURGE` / `HIGH_STAGNATION` / `PUNCTURE`（前処理 P）／ `DANGER` / `QUEUE_DIVERSITY`
```

§5.3 の次の行を置き換える。

```markdown
- 多様性超過やスコア超過の場合は、即時最適化へ進む（QUEUED ではなく TRIGGERED）。
```

置き換えた後は次のとおりである。

```markdown
- 多様性超過の場合は、即時最適化へ進む（QUEUED ではなく TRIGGERED）。
```

## 7. モジュール設計 v0（`design/flow_control/flow_control_module_design_v0.md`）

§3.5 の停滞警戒の行の最後の文を置き換える。

```markdown
最後に成り立つと判定してから M 分を超えて途切れたとき、成り立たないと判定したサイクル、対象外になったサイクルでは計時をやり直す（数理 v0 §9.2.1）。
```

置き換えた後は次のとおりである。

```markdown
最後に成り立つと判定してから M 分を超えて途切れたとき、成り立たないと判定したサイクル、対象外になったサイクル、組合せ発火が成り立ったサイクル（キューに積むだけのときを含む）では計時をやり直す（数理 v0 §9.2.1）。
```

§4.3 の手順 5 の停滞警戒の括弧書きを置き換える。

```text
     （しきい値を超える途切れは観測分解能 1 つ分だけ数え、M 分を超える途切れ、成り立たないサイクル、対象外のサイクルでは計時をやり直す。§3.5）
```

置き換えた後は次のとおりである。

```text
     （しきい値を超える途切れは観測分解能 1 つ分だけ数え、M 分を超える途切れ、成り立たないサイクル、対象外のサイクル、組合せ発火が成り立ったサイクルでは計時をやり直す。§3.5）
```

§3.6 の `QueuedTrigger` から次の行を削除する。

```text
  accumulated_score:       float
```

§3.10 の `ResolvedConfig` から次の行を削除する。

```text
  queue_score_threshold:                float       // クールタイム中スコア超過判定
```

§3.13 の `TriggerEvidence.source` を置き換える。

```text
  source:               enum { SURGE, HIGH_STAGNATION, PUNCTURE, DANGER, QUEUE_SCORE, QUEUE_DIVERSITY,
                               QUEUE_EXPIRED }
```

置き換えた後は次のとおりである。

```text
  source:               enum { SURGE, HIGH_STAGNATION, PUNCTURE, DANGER, QUEUE_DIVERSITY, QUEUE_EXPIRED }
```

§4.3 の手順 4 の 2 行を置き換える。

```text
     - 通常トリガーが検出されたら state'.trigger_queue に追加（スコア加算／多様性カウント）
     - 多様性 or スコア超過で 即時 TRIGGERED
```

置き換えた後は次のとおりである。

```text
     - 通常トリガーが検出されたら state'.trigger_queue に追加（同一ルートは last_fired_at を更新／多様性カウント）
     - 多様性超過で 即時 TRIGGERED
```

§4.3 の手順 5 のパンクの行を置き換える。

```text
     v̄_e と s̃_e は直近 3 分の窓と今回値の平均とし、スコアは (W_e/W_e^0)/κ とする。
```

置き換えた後は次のとおりである。

```text
     v̄_e と s̃_e は直近 3 分の窓と今回値の平均とする。
```

実装の状態の節の次の行を置き換える。

```markdown
  - 時間切れで再キューするとき、危険フラグ起点のトリガーも含めて、種類を SURGE、スコアを 1 として積み直す。
```

置き換えた後は次のとおりである。

```markdown
  - 時間切れで再キューするとき、危険フラグ起点のトリガーも含めて、種類を SURGE として積み直す。
```

## 8. spec-base（`spec-base/context/flow_control.md`）

ドメインイベントの表の `QueueMergedFired／QueueDiscarded` の行を置き換える。

```markdown
| QueueMergedFired／QueueDiscarded | `updated_detection_state.trigger_queue` からの除去。統合の根拠は `diagnostics.trigger_evidences`（`QUEUE_SCORE`／`QUEUE_DIVERSITY`） |
```

置き換えた後は次のとおりである。

```markdown
| QueueMergedFired／QueueDiscarded | `updated_detection_state.trigger_queue` からの除去。統合の根拠は `diagnostics.trigger_evidences`（`QUEUE_DIVERSITY`） |
```

`spec/flow_control/flow_control_context.md` は `scripts/generate_spec.py` で作り直す。

## 9. 既定値と単位

| 項目 | 変更前 | 変更後 |
|---|---|---|
| `queue_score_threshold` | 既定 80（Observation が送る値。Flow Control の内部の既定は 5）。単位はスコア（無次元） | 削除 |
| `queue_diversity_threshold` | 既定 3。単位はルートの数。判定は「超える」 | 変えない |
| `retrigger_reset_quiet_cycles` | 既定 3。単位は観測サイクル | 変えない |
| `max_consecutive_skips` | 単位は観測サイクル | 変えない |

`retrigger_reset_quiet_cycles` は観測サイクルを数えるので、端末の構成で静かな時間の長さが変わる。
ただし、このカウンタが影響するのは再発火の回数（`arc_retrigger_counts`）だけである。
再発火の回数は `retrigger_warning_threshold` と比べて `RETRIGGER` の警告を出すだけで、発火の判定には使わない。
発火の時刻には影響しないので、分への換算はしない。

## 10. proto と設定の帰結

tolo-flow-control の `proto/tolo/flow/v1/flow.proto` を次のように変える（同じコミットで生成コードも作り直す）。

| メッセージ | 削除する欄 | 予約 |
|---|---|---|
| `ResolvedConfig` | `optional double queue_score_threshold = 10;` | `reserved 10; reserved "queue_score_threshold";` |
| `QueuedTrigger` | `double accumulated_score = 4;` | `reserved 4; reserved "accumulated_score";` |
| `TriggerEvidenceSource` | `TRIGGER_EVIDENCE_SOURCE_QUEUE_SCORE = 5;` | `reserved 5; reserved "TRIGGER_EVIDENCE_SOURCE_QUEUE_SCORE";` |

`QueueScoreEvidence` に当たる proto の欄はない（根拠は `source` と共通の欄で表す）。
リリース済みのバージョン（v0.7.3 まで）は `diagnostics.trigger_evidences` を応答に入れていないので、`TRIGGER_EVIDENCE_SOURCE_QUEUE_SCORE` はリリース済みのバージョンからは送られていない。

互換性は次のとおりである。

- 古い Observation から新しい Flow Control：Observation は gRPC でバイナリの protobuf を送る。予約した欄 10 と欄 4 は未知の欄として読み飛ばすので、リクエストは通る。
- 新しい Observation から古い Flow Control：古い Flow Control は `queue_score_threshold` を必須として読むので、リクエストを拒む。Flow Control を先に入れ替える。
- 保存した検知状態と応答：Observation は保存した状態を `protojson.UnmarshalOptions{DiscardUnknown: true}` で読むので、`accumulatedScore` の欄と `TRIGGER_EVIDENCE_SOURCE_QUEUE_SCORE` の値は読み込むときに捨てる。

tolo-observation は次のように変える。

- `internal/infra/connect/flow_client.go` の `QueueScoreThreshold` を `nil` にする。新しい既定値は送らない。生成コードを作り直した後に行ごと削除する。
- `internal/infra/connect/flow_client_test.go` の `TestNewOptimizeRequestSendsQueueScoreThresholdOfEighty` を削除する。
- この変更を含む flow-control のリリースの後に、`Taskfile.yml` の `FLOW_CONTROL_PROTO` を更新し、`buf.gen.flow.yaml` で生成コードを作り直す。

## 11. 不変性の言明

Lean で扱うための形にする。

### 定義

- クールタイムを $C = [t_0, t_0 + T)$ とする。$t_0$ は直前の発火の時刻、$T$ は `cooldown_duration_min` である。
- 観測サイクルの時刻の列を有限の多重集合 $\Pi \subset \mathbb{R}$ とする。同じ時刻のサイクルが複数あってよい。サイクルの最大の間隔を $g(\Pi) = \max_k (\tau_{k+1} - \tau_k)$ とする。
- ルート $e$ について、$\Pi \cap C$ のうち組合せ発火（またはパンク）が成り立ったサイクルの集合を $H_e^\Pi$ とし、$h_e^\Pi = \min H_e^\Pi$（空なら $\infty$）とする。
- $t_0$ の発火は `optimized` で確定し、そのときキューは空になる（モジュール設計 v0 §4.9）。
- $C$ の中で危険フラグによる発火はない。このとき $C$ の中の即時の発火は多様性の条件によるものだけなので、最初の即時の発火まで、取り消しや時間切れでキューの事象が消えたり積み直されたりすることはない。鮮度ガードはクールタイムが明けた後にだけ働く。
- 以上のもとで、時刻 $\tau$ のキューの起点のルートの集合は $E^\Pi(\tau) = \{ e : H_e^\Pi \cap [t_0, \tau] \ne \emptyset \}$ である。
- 多様性しきい値を $N \in \mathbb{N}$ とする。

### 変更後の規則

サイクル $\tau \in \Pi \cap C$ で即時に発火するのは、$|E^\Pi(\tau)| > N$ のときに限る。
最初の即時の発火の時刻は

$$
t^*_\Pi = \min \{ \tau \in \Pi \cap C : |E^\Pi(\tau)| > N \} = h^\Pi_{(N+1)}
$$

である。$h^\Pi_{(k)}$ は $\{h^\Pi_e\}_e$ を小さい順に並べた $k$ 番目の値で、該当がなければ $\infty$ とする。

### 命題 1（回数によらない）

$t^*_\Pi$ は $(h^\Pi_e)_e$ だけの関数である。
二つの $(\Pi, (H_e))$ と $(\Pi', (H'_e))$ で、すべての $e$ について $\min H_e = \min H'_e$ なら、$t^*_\Pi = t^*_{\Pi'}$ である。
とくに、$H_e$ に $h_e$ より後のサイクルを足しても、同じ時刻のサイクルを重ねても、$t^*$ は変わらない。

### 命題 2（ずれの上限）

$$
\left| t^*_\Pi - t^*_{\Pi'} \right| \le \max_e \left| h^\Pi_e - h^{\Pi'}_e \right|
$$

順序統計量 $x \mapsto x_{(k)}$ は $\ell^\infty$ のノルムで 1-リプシッツだからである。

### 仮定と系

仮定 (H)：同じ人の流れのもとで、各ルートの最初の発火の時刻のずれは観測サイクルの最大の間隔を超えない。すなわち $|h^\Pi_e - h^{\Pi'}_e| \le \max(g(\Pi), g(\Pi'))$。
(H) は検出器の性質で、端末ごとの計測の揺れがある場合は成り立たない。D の測定の食い違い（10 回の合計で 6〜17）は、この揺れで最初の提案の時刻がずれたことから出た。最初の提案の時刻が 1 分以内でそろった回では、提案から次の発火までの時間は送り方によらず同じだった。

系：(H) のもとで $|t^*_\Pi - t^*_{\Pi'}| \le \max(g(\Pi), g(\Pi'))$。

### 続けて発火するとき

命題 2 と系は一つのクールタイムの中の最初の即時の発火についての言明である。
発火するとクールタイムと停滞警戒の計時をやり直すので、次のクールタイムの $h_e$ は直前の発火の時刻に $M + \delta_\Pi$ を足した時刻以後になる。$\delta_\Pi \in [0, g(\Pi)]$ である。
このため、二つの送り方での $k$ 回目の発火の時刻のずれは、発火のたびに最大 $\max(g(\Pi), g(\Pi'))$ ずつ積み重なり、$k \cdot \max(g(\Pi), g(\Pi'))$ を超えない。
クールタイムどおりに 60 分ごとに発火する場面では、1 時間に最大 1 サイクル分のずれである。
4 つ以上のルートで条件が続き、多様性の条件で $M + \delta_\Pi$ ごとに発火し直す場面では、1 時間に約 11 回発火するので、ずれは 1 時間に最大で約 11 サイクル分になる。
流量が増え続ける場面を多様性の条件を既定のまま 5 回動かすと、発火の間隔は端末 1 台で 5.5 分、4 台が同じ時刻に報告すると 5.0 分で、140 分の発火の回数は 17 回と 18〜19 回だった。

### 変更前の規則が満たさないこと

変更前は $\tau$ で $S^\Pi(\tau) = \sum_e \sum_{\sigma \in H^\Pi_e,\ \sigma \le \tau} c_e(\sigma) > \theta$ でも即時に発火した。$c_e(\sigma) \ge 1$ は発火ごとのスコア、$\theta$ は `queue_score_threshold` である。
停滞警戒の計時を発火ごとにやり直すので、条件が続くと $H^\Pi_e = \{ h_e + k(M + \delta_\Pi) : k = 0, 1, \dots \}$ となる。$M$ は継続時間、$\delta_\Pi$ は計時をやり直した後の最初のサイクルまでの間隔である。
ルートが 1 つで $c_e \equiv c$ のとき、超える時刻は $t^*_\Pi = h_e + (\lfloor \theta / c \rfloor)(M + \delta_\Pi)$ で、

$$
t^*_\Pi - t^*_{\Pi'} = \lfloor \theta / c \rfloor \, (\delta_\Pi - \delta_{\Pi'})
$$

となる。右辺は $\theta / c$ に比例し、$g(\Pi)$ で抑えられない。$\theta = 80$、$c = 5$、端末 1 台が 30 秒ごと（$\delta = 0.5$ 分）と 4 台が同じ時刻（$\delta = 0$）なら 8 分である。

### クールタイムの明けのまとめた発火

まとめた発火は $t_0 + T$ 以後の最初のサイクル $\tau^\text{end}_\Pi$ で、キューが空でなく鮮度ガードを満たすときに起きる。
$|\tau^\text{end}_\Pi - \tau^\text{end}_{\Pi'}| \le \max(g(\Pi), g(\Pi'))$ である。
鮮度ガードの「最後の発火から $X$ 分以内」は、最後の発火の時刻 $\max H_e$ を使う。
条件が続く場合は、ルートが停滞警戒中であるという別の条件で満たされる。
条件が止んだ直後は、$\max H_e$ が送り方で最大 $M + \delta$ ずれるので、境界の近くで結果が変わりうる。これは本変更の前からあり、本変更では変えない。
