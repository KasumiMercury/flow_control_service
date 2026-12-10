# 推定 OD の合計の大きさと揺れ

調査日: 2026-12-10

MER-425 の調査の記録である。
迂回候補加重の強調量の調査（draft PR #212）で、推定 OD の合計が学校では真値の 3% しかなく、会場では真値の 0.98 倍だがサイクルごとの変動係数が 0.35 あることが分かった。
この 2 つの数値がどこから来るかを確かめ、需要推定（Forecasting）の中でパラメータを足さずに直せるかを試した。
数値はすべてシミュレーション（develop 87b244b、乱数の種 5 つ、発火の 2 場面だけ 10 個）で求めた。実際の映像では確かめていない。

## 結論

- 会場の変動係数 0.33〜0.35 は、入口のライン `e_in_j1` の 30 秒ごとの計数の揺れそのものである。推定 OD の合計はサイクルごとにこのラインの流量と一致する（相関 1.00、比 1.00）。需要推定は揺れを広げていない。揺れの内訳は、人の到着のポアソン揺れ（カメラの揺れを止めると 0.29。12 人の計数の $1/\sqrt{12} = 0.29$ と合う）とカメラの揺れ（到着を等間隔にすると 0.16）で、両方を止めると 0.005 になる。
- 学校の 3% は、ADR-0145 が「推定しない」と決めた平常時の入れ替わりそのものである。学校の真値 40 人/分はすべて混在ノード（各階のエレベーターホールと 6 階の集会）で留まってから出ていく移動である。入口は入りと出が 2 人/分ずつで、入口から入口への組は自己 OD として除かれる。カメラの揺れと到着の揺れを止めると、推定 OD は毎サイクル空になる。3% はすべて揺れで立った組である。
- 会場の揺れは、需要推定の入力を急増判定と同じ 30 分窓の最小二乗直線の今の時刻の値（以下「窓の当てはめ値」）にすると、変動係数が 0.33 から 0.08 に、真値との誤差が 0.26 から 0.06 に下がる。新しい調整値は要らない。強調量 $D$ も窓の値にすると（5fa688b と同じ考え方）、平常時の `probe_ri_l1` は 0.42 から 0.03 になる。
- ただし採らない。急増と持続の場面で、続く発火どうしの重要度の差（`fire_ri_l1`）が、OD を真値にしたときの差を超えて増える。`venue-persist-plateau` では 1.26（真値 OD では 1.25）が 1.95 に、`venue-worsen-with-diversity-k1-per-report` では 2.52（真値 OD では 2.99）が 3.63 になる。強調量も窓の値にしても 1.29〜1.48 と 2.77〜3.12 で、真値 OD の 0.77〜0.89 と 2.19〜2.51 を上回る。後者は 10 個の種のうち 9 個で `win` だけの場合より大きい。真値の OD の提案との差（`fire vs oracle`）はほとんど変わらない（0.46 が 0.40〜0.45、0.40 が 0.31〜0.34）。発火の提案が真値から離れはしないが、発火ごとに真値よりも大きく動く。理由は突き止めていない（「発火の場面」）。
- 学校の欠落をパラメータを足さずに減らす方法は見つからなかった。辺が 1 本の混在ノードを終端として扱うと、合計は真値の 0.11 倍に増えるが、平常時の `probe_ri_l1` は 0.52 から 1.92 に増える。
- 実装、仕様の更新、ADR は行わない。ADR-0153 は使わない。

## 測り方

`explain.py` は `experiments/od_stability/_harness.py` の `simulate` を使い、ハンドラの需要推定を包んで、サイクルごとに推定 OD の合計、真値の合計、入口のラインの流量、再現残差、ノードごとの生成量と滞在を記録する。
原因の切り分けには `_harness.py` の切り替え（`camera_off`、`crowd_regular`、`oracle_stay`）をそのまま使った。

`probe.py` は同じ `simulate` に次の切り替え（arm）を `mock.patch` で当てる。
平常時の 2 場面では 30〜60 分の各サイクルで `e_j1_hallA`（会場）か `e_north_stairs_f5_6`（学校）をトリガーにして最適化を呼ぶ（PR #212 の「仮の発火」と同じ）。

| arm | 内容 |
|---|---|
| `base` | 変更なし |
| `odwin` | 需要推定に渡すベクトル型の流量を、エッジごとに 30 分窓の流量平均に合わせる。向きの内訳は今回の観測の比を使う |
| `odwinols` | `odwin` の平均の代わりに、30 分窓の点列（急増判定の `line` と同じもの）の最小二乗直線の今の時刻の値を使う。負なら 0 とする |
| `odwin5` | `odwin` の窓を 5 分にする（比較のために試した。5 分という値は新しい調整値になる） |
| `win`、`winols` | 強調量 $D$ の観測流量を 30 分窓の平均または当てはめ値にする（5fa688b の式を `mock` で当てた） |
| `dead_end` | 辺が 1 本の混在ノードを `GOAL` として扱う（`_harness.py` の切り替え） |
| `off` | 迂回候補加重を外す。`lift` の基準 |

`+` でつないだ arm は両方を当てる。
`lift`、`probe_ri_l1`、`fire_ri_l1` には PR #212 と同じ定義を使う。`oracle fire_ri_l1` は、同じ発火で OD を全移動の真値に差し替えた提案の、続く発火どうしの差の L1 である。
`OD err` はサイクルごとの |推定の合計 − 真値の合計| の平均を真値の合計の平均で割った値、`demand CV ratio` は推定 OD の合計の変動係数を観測した流量の合計の変動係数で割った値（`_harness.py` の `cv_ratio`）である。
発火の時刻はすべての arm で `base` と一致した。需要推定は検出の入力ではないので、これは当然の結果で、検証の材料にはならない。

## 会場の揺れ

| arm | `venue-steady-noise` OD/真値 | OD の変動係数 | 入口ラインの変動係数 | 相関 |
|---|---|---|---|---|
| `base` | 0.99 | 0.33 | 0.33 | 1.00 |
| `camera_off` | 0.99 | 0.29 | 0.29 | 1.00 |
| `crowd_regular` | 1.00 | 0.16 | 0.17 | 1.00 |
| `camera_off+crowd_regular` | 1.00 | 0.005 | 0.005 | 1.00 |

会場のベクトル型のアークはすべて観測され、どのノードも入口か出口が 1 本なので、OD は前方伝播で決まる。
入口 `in` の生成量は入口のラインの流量そのもので、ホールの終端割合は ΔOcc から決まり平常時はほぼ 0 なので、OD の合計は入口のラインの流量に一致する。
`venue-steady-noise` と `venue-persist-plateau` の `base` の全サイクル（1205 と 1405）で、すべてのノードの解像度が `TURNING_EXACT` だった。IPF も重力モデルも使われていない。
PR #212 の言う「推定 OD の合計の揺れ」は、強調量 $D$（`e_j1_hallA` のライン）と $f^*$（入口のライン）が別々のラインの 30 秒の計数から来ていて、それぞれ独立に揺れることを指す。

## 学校の欠落

| arm | `school-steady-noise` OD/真値 | 再現残差 |
|---|---|---|
| `base` | 0.029 | 0.77 |
| `camera_off` | 0.024 | 0.87 |
| `crowd_regular` | 0.026 | 0.74 |
| `camera_off+crowd_regular` | 0.000 | 1.00 |
| `oracle_stay` | 0.875 | 0.17 |

揺れのないサイクル（30 分）では、生成量があるのは入口の 2 人/分だけで、滞在があるのも入口の 2 人/分だけだった。入口から入口への組は自己 OD なので OD は空になる。
揺れのあるサイクルでは、6 階の集会 `floor6_goal`（人数の観測がなく、滞在は保存則 (d) $\max(0,\ A_v - P_v)$ で決まる）に 30 秒の出入りの差が滞在として立ち、ホールには ΔOcc の揺れが生成量か滞在として立つ。この組が真値の 3% になる。
滞在を真値にすると（`oracle_stay`）、合計は真値の 0.875 倍に戻り、再現残差は 0.17 に下がる。欠落は滞在の推定から来ている。
流量と ΔOcc が決めるのは $A_v - P_v$ だけなので、ホールで留まってから出ていく人と通り過ぎる人は区別できない（ADR-0145）。
学校の流れは 6 階から南階段を下りてホールに入り、北階段を上って 6 階に戻る輪になっている。ホールを通過とみなすと、この輪は 6 階から 6 階への移動になり、自己 OD として除かれる。

辺が 1 本の混在ノードを終端として扱う案（`dead_end`）は構造だけで決まり、調整値は要らない。
6 階の集会が 20 人/分を吸収し、20 人/分を生成する。
ただしホールが吸収も生成もしないので、6 階の生成量の行き先は入口の 2 人/分しかなく、合計は 0.11 倍にしかならない。平常時の `probe_ri_l1` は 0.52 から 1.92 に増え、OD の変動係数は 1.58 から 0.81 に下がった。採らない。

再現残差は学校で 0.77（揺れなしで 1.00）、会場で 0.16 だった。数理 v0 §10.3 は、残差が大きいときは「距離 prior 寄りの解に縮退し、診断・フィードバックに記録する」とする。
今の実装では、残差は `feedback_values.forecast_summary.reproduction_error` と `node_confidence` に入るだけで、縮退も診断の警告もない。`WarningCode.LOW_COVERAGE` は定義されているが、どこからも出されていない。

## 窓の値を入力にした場合

平常時の結果である。

| 場面 | arm | OD/真値 | OD の変動係数 | OD err | `probe_ri_l1` | lift | demand CV ratio |
|---|---|---|---|---|---|---|---|
| `venue-steady-noise` | `base` | 0.99 | 0.33 | 0.26 | 0.42 | 0.38 | 1.08 |
| | `win` | 0.99 | 0.33 | 0.26 | 0.37 | 0.41 | 1.08 |
| | `odwin` | 0.98 | 0.04 | 0.03 | 0.48 | 0.37 | 0.14 |
| | `odwin+win` | 0.98 | 0.04 | 0.03 | 0.02 | 0.38 | 0.14 |
| | `odwinols` | 0.98 | 0.08 | 0.06 | 0.48 | 0.37 | 0.25 |
| | `odwinols+win` | 0.98 | 0.08 | 0.06 | 0.03 | 0.38 | 0.25 |
| | `odwinols+winols` | 0.98 | 0.08 | 0.06 | 0.03 | 0.39 | 0.25 |
| | `odwin5` | 0.98 | 0.09 | 0.07 | 0.48 | 0.37 | 0.30 |
| `school-steady-noise` | `base` | 0.03 | 1.58 | 0.97 | 0.52 | 1.00 | 6.54 |
| | `odwinols` | 0.03 | 1.43 | 0.97 | 0.44 | 1.00 | 5.89 |
| | `odwinols+win` | 0.03 | 1.43 | 0.97 | 0.46 | 1.00 | 5.89 |

OD だけを窓の値にしても `probe_ri_l1` は 0.42 から 0.48 に増える。PR #212 の `odtot`（0.48）と同じで、強調量 $D$ が今回の計数のまま揺れるからである。$D$ も窓の値にしたときだけ 0.02〜0.03 に下がる。
学校は大きさが変わらない。欠落の元が流量の揺れではないからである。

30 分窓の平均（`odwin`）は急増に遅れる。発火時の OD の合計は真値に対して `venue-persist-plateau` で 1.10 倍から 0.71 倍に、`venue-surge-ramp4` で 0.84 倍から 0.53 倍に下がり、`fire vs oracle` は 0.42 から 1.16、0.55 から 0.92 に増えた。
当てはめ値（`odwinols`）は直線の傾きを含むので遅れが小さく、発火時の OD の合計は 0.80〜0.90 倍だった。以下は当てはめ値を使う。
`venue-fill-drain` でホールを起点とする OD（ホールの生成量は ADR-0145 の ΔOcc から決まる）は、はける間 4.39 人/分、はけた後 2.69 人/分で、`base` と同じだった。窓の値はホールの生成量の遅れを増やさない。
`venue-steady-dip`（hallA を通る流れが 30 分から 10 分だけ 0.3 倍に落ちる）と `venue-fill-drain` で、当てはめ値が負になって 0 にした回数は 0 だった。
今回の流量が 0 で窓の値が正のエッジは、向きが分からないので 0 のままにした。エッジとサイクルの組の約 3%（`venue-steady-dip` の 5 個の種の合計で 315 回）がこれに当たる。

## 発火の場面

10 個の種の結果である。

| 場面 | arm | lift | `fire_ri_l1` | `oracle fire_ri_l1` | `fire vs oracle` | 発火時 OD/真値 |
|---|---|---|---|---|---|---|
| `venue-persist-plateau` | `base` | 0.28 | 1.26 | 1.25 | 0.46 | 1.05 |
| | `win` | 0.13 | 0.86 | 0.77 | 0.39 | 1.05 |
| | `winols` | 0.19 | 0.99 | 0.89 | 0.43 | 1.05 |
| | `odwinols` | 0.38 | 1.95 | 1.25 | 0.45 | 0.89 |
| | `odwinols+win` | 0.20 | 1.29 | 0.77 | 0.40 | 0.89 |
| | `odwinols+winols` | 0.27 | 1.48 | 0.89 | 0.42 | 0.89 |
| `venue-worsen-with-diversity-k1-per-report` | `base` | 0.19 | 2.52 | 2.99 | 0.40 | 0.98 |
| | `win` | 0.07 | 1.85 | 2.21 | 0.33 | 0.98 |
| | `winols` | 0.12 | 2.13 | 2.51 | 0.37 | 0.98 |
| | `odwinols` | 0.27 | 3.63 | 2.97 | 0.34 | 0.94 |
| | `odwinols+win` | 0.13 | 2.77 | 2.19 | 0.31 | 0.94 |
| | `odwinols+winols` | 0.19 | 3.12 | 2.49 | 0.33 | 0.94 |

`venue-persist-plateau` は 10 個の種のうち 7 個で 2 回発火し、続く発火の組は 7 組である。`venue-worsen-*` は 10 組である。
`base`、`win`、`winols` の `fire_ri_l1` は、同じ強調量の真値 OD の値との差が −0.47〜+0.10 に収まる。OD を窓の当てはめ値にすると、どの強調量の組み合わせでも真値 OD の値を 0.52〜0.70 上回る。

理由の仮説の 1 つは次のとおりで、測ったのは発火時の OD/真値と lift だけである。
発火は計数が高いサイクルに起きるので、`base` の OD も強調量 $D$ も発火のサイクルでは同じように上振れする（発火時の OD/真値が 1.05）。
OD だけを窓の値にすると $f^*$ だけが上振れしなくなり、強調の相対的な重み（lift）が 0.28 から 0.38 に増える。
トリガーの集合が発火ごとに変わり、除外 (i) で強調が出たり消えたりするので（PR #212）、強調の重みが大きいほど発火どうしの差が大きくなる。
ただし強調量も同じ当てはめ値にした `odwinols+winols` でも、lift は 0.27 で `base` と同じなのに、`fire_ri_l1` は真値 OD の 0.89 を超えて 1.48 になる。`venue-worsen-*` では `base` の発火時の OD/真値が 0.98 で上振れがないのに、`fire_ri_l1` は `winols` の 2.13 から `odwinols+winols` の 3.12 に増える（`venue-persist-plateau` では 0.99 から 1.48）。この仮説では説明しきれない。
`odwinols+winols` の `venue-persist-plateau` の種 1〜3 で 1 回目と 2 回目の発火の重要度を比べると、主経路（`e_in_j1`、`e_j1_hallA`、`e_hallA_j2`、`e_j2_out` の A→B）が 0.16〜0.21 上がり、`e_j1_j2` が 0.17〜0.21 下がる。`winols` だけの場合は、強調の乗る 3 本（`e_j1_hallB`、`e_hallB_j2`、`e_hallA_j2` の B→A）が 0.14〜0.18 動くだけである。増えた分は強調の出入りではなく、$f^*$ の配分の動きである。なぜ配分が動くかは突き止めていない。

`venue-surge-step3` の `fire vs oracle` は 0.78 から 0.00 になったが、発火は 5 個の種で 2 回しかないので、改善とは数えない。
`venue-persist-plateau-cold5`（履歴なしで始まり、5 分後に急増が始まる）では、`fire vs oracle` は `base` の 0.38 が `odwinols` で 0.30、`odwinols+win` で 0.17 だった。窓の点が少ないときは今回の値だけ、または少ない点の当てはめ値になる。

## 取りうる方針

1. 窓の当てはめ値を需要推定の入力にし、強調量 $D$ も同じ窓の値にする（5fa688b と同時に入れる）。平常時の揺れは 0.42 から 0.03 に減る。急増と持続の場面では、発火どうしの提案の差が真値 OD の場合より大きくなる。差の残りの原因を突き止めるまでは入れない方がよい。
2. 窓の当てはめ値を需要推定の入力にするだけにする。平常時の `probe_ri_l1` は 0.48 で悪くなり、発火どうしの差も増える。採らない。
3. Observation が `directional_flow_samples`（スキーマにはある）を常に送るようにし、向きの内訳も窓から取る。今回の流量が 0 のエッジの扱いがなくなるが、上の 1 の問題は残る。
4. 学校の欠落は今の仕様のまま推定しない。代わりに、再現残差が大きいことを診断で伝える（数理 v0 §10.3 の「診断・フィードバックに記録する」の実装）。警告にするには閾値が要り、新しい調整値になる。残差の値をそのまま診断に出すだけなら調整値は要らない。
5. 今のままにする。

## 確かめていないこと

- `odwinols+winols` で発火どうしの差が真値 OD より大きくなる理由。
- 5fa688b のコミットそのもの。`win` は同じ式を `mock` で当てた。
- 学校の発火の場面（`school-spread-k1-per-report`）では 30 分窓の平均だけを測った（`fire vs oracle` 10.45 が 10.44）。当てはめ値は測っていない。
- 再現残差と `node_confidence` が窓の値で下がることが最適化の重みに与える影響は、上の表の数値に含まれるが、切り分けていない。
- `ring-transfer`（Closed モード）では、OD の合計は真値の 0.10 倍が 0.08 倍、再現残差は 3.72 が 1.28 になった。提案は測っていない。
- devtools の `run-all`、fuzz、縮退の表の行は、`src/` を変えていないので確かめていない。
- 実際の映像での揺れ。

## 再現

```
uv run python experiments/od_magnitude/explain.py 5 base,camera_off,crowd_regular,camera_off+crowd_regular,oracle_stay venue-steady-noise,school-steady-noise,venue-persist-plateau explain 6
uv run python experiments/od_magnitude/probe.py 5 base,win,odwin,odwin+win,off,odwin+off,dead_end,dead_end+win,dead_end+off venue-steady-noise,school-steady-noise steady 6
uv run python experiments/od_magnitude/probe.py 5 base,win,odwin,odwin+win,off,odwin+off venue-persist-plateau,venue-surge-ramp4,venue-surge-step3,school-spread-k1-per-report,venue-persist-plateau-cold5,venue-surge-ramp4-hist0,venue-fill-drain fires 6
uv run python experiments/od_magnitude/probe.py 5 odwin5,odwinols,odwin5+win,odwinols+win,odwin5+win5,odwinols+winols,odwin5+off,odwinols+off,win5,winols venue-steady-noise,school-steady-noise,venue-persist-plateau,venue-surge-ramp4,venue-surge-step3,venue-persist-plateau-cold5 variants 7
uv run python experiments/od_magnitude/probe.py 5 base,win,odwinols,odwinols+win,odwinols+off,off,odwin5 venue-persist-plateau,venue-surge-step3,venue-fill-drain,venue-fill-drain-clean,venue-steady-dip,ring-transfer recheck 7
uv run python experiments/od_magnitude/probe.py 10 base,win,winols,odwinols,odwinols+win,odwinols+winols,off,odwinols+off venue-persist-plateau,venue-worsen-with-diversity-k1-per-report persist10 7
uv run python experiments/od_magnitude/analyze.py steady
```

1 回の計算は `_devout/od_magnitude/` に保存し、同じ条件の再実行では読み直す。条件や記録する項目を変えたらこのディレクトリを消す。
`results/*.json`（合わせて約 19 MB）はコミットせず、`analyze.py` の出力を `results.md` に置いた。
計算機はほかの実験と共有で、各実行は 6〜7 並列で数分〜20 分かかった。
