# 迂回候補加重の強調量の尺度

調査日: 2026-12-10

MER-425 の調査の記録である。
迂回候補加重の強調量 $D$ と最適化フロー $f^*$ の尺度の食い違いが、平常時の重要度の揺れを生むかを確かめた。
数値はすべてシミュレーション（develop 87b244b、5 seed）で求めた。

## 結論

- 仮説は venue の平常時で成り立った。$D$ は観測した流量の大きさで決まり、$f^*$ は推定 OD の合計で決まる。両者の和を最大値で正規化するので、推定 OD の合計が揺れると強調の相対的な重みが動く。$D$ を 30 分窓の平均にしたうえで推定 OD の合計を真値にそろえると、`venue-steady-noise` の `probe_ri_l1` は 0.42 から 0.02 になった。片方だけでは 0.37 と 0.48 で、ほとんど下がらない。
- 推定 OD の合計を真値にそろえる操作は実装できないので、代わりに $D$ を $f^*$ の尺度に直す案（観測辺の $\sum f^* / \sum \hat f^\text{obs}$ を掛ける）を試した。窓の平均と組み合わせると 0.04 になり、強調の持ち上げ（後述の lift）は 0.38 から 0.31 に下がるだけだった。
- この案は採らない。数理 v0 §11.1.7 は、OD 推定が観測済み動線に需要を帰属できないときにも観測した流量で強調するために $\max(f^*, \hat f^\text{obs})$ を置いている。尺度を合わせるとこの働きがなくなる。学校では推定 OD の合計が真値の 3% しかなく、lift は `school-steady-noise` で 1.00 から 0.10、`school-spread-k1-per-report` で 0.69 から 0.16 に下がった。`school-steady-noise` の `probe_ri_l1` は 0.52 から 4.56 に増え、強調を外したとき（4.58）と同じになった。今の 0.52 は、大きな $D$ が推定 OD の揺れを隠している値である。
- 発火のたびに `e_hallA_j2` の B→A の強調が出たり消えたりするのは、トリガーの集合が変わるためである。`e_hallA_j2` もトリガーになった発火では、両方の起点のすべての迂回候補が他のトリガーエッジを通るので、§11.1.7 の除外 (i) で強調が 0 になる。仕様どおりの動きである。
- 実装の変更、仕様の更新、ADR は行わない。

## 測り方

`probe.py` は `experiments/od_stability/_harness.py` の `simulate` を使い、切り替え（arm）を `mock.patch` で当てる。
`compute_detour_emphasis` を包み、呼び出しごとに推定 OD の合計、真値の合計、$f^*$ の最大値、強調の最大値、トリガーの集合、各候補パスを除外した理由と割当量を記録する。
平常時のシナリオは発火しないので、30〜60 分の各サイクルで `e_j1_hallA`（venue）または `e_north_stairs_f5_6`（学校）をトリガーにして最適化を呼ぶ（以下「仮の発火」）。

| arm | 内容 |
|---|---|
| `base` | 変更なし（$D = \max(f^*_{e^*}, \hat f^\text{obs}_{e^*})$、$\hat f^\text{obs}$ は今回の観測） |
| `odtot` | 仮の発火の推定 OD を、各組の比を保ったまま真値の合計に合わせる（診断用。実際の発火には当てない） |
| `glob` | 観測した流量に、観測のある辺の $\sum f^*_e / \sum \hat f^\text{obs}_e$ を掛けてから強調量を求める |
| `win` | $\hat f^\text{obs}$ を急増判定と同じ 30 分窓の流量平均にする（5fa688b と同じ式を `mock` で当てた。コミットそのものは使っていない） |
| `fstar` | $D = f^*_{e^*}$（観測した流量を使わない） |
| `off` | 迂回候補加重を外す |

`+` でつないだ arm は両方を当てる。
`lift` は、同じ呼び出しの重要度から `off` の重要度を引いた差の最大値の平均で、強調がどれだけ重要度を持ち上げたかを表す。
発火の時刻はすべての arm で `base` と一致した。

## 平常時の仮の発火

`probe_ri_l1` は続くサイクルの重要度の差の L1 の平均、`oracle_ri_l1` は OD を真値にしたときの同じ値である。括弧の中は seed ごとの値である。

| シナリオ | arm | `probe_ri_l1` | `oracle_ri_l1` | lift |
|---|---|---|---|---|
| `venue-steady-noise` | `base` | 0.42 (0.48 0.42 0.41 0.44 0.35) | 0.48 | 0.38 |
| | `odtot` | 0.48 (0.52 0.45 0.53 0.48 0.43) | 0.48 | 0.37 |
| | `win` | 0.37 (0.44 0.35 0.40 0.38 0.30) | 0.01 | 0.41 |
| | `win+odtot` | 0.02 (0.02 0.01 0.02 0.02 0.02) | 0.01 | 0.38 |
| | `glob` | 0.32 (0.38 0.32 0.30 0.35 0.27) | 0.31 | 0.31 |
| | `win+glob` | 0.04 (0.07 0.05 0.02 0.05 0.02) | 0.01 | 0.31 |
| | `fstar` | 0.03 | 0.00 | 0.00 |
| | `off` | 0.02 | 0.00 | 0.00 |
| `school-steady-noise` | `base` | 0.52 (0.53 0.29 0.56 0.57 0.66) | 0.27 | 1.00 |
| | `win` | 0.58 | 0.00 | 1.00 |
| | `odtot` | 5.28 | 0.27 | 0.39 |
| | `glob` | 4.61 | 0.07 | 0.11 |
| | `win+glob` | 4.56 | 0.00 | 0.10 |
| | `off` | 4.58 | 0.00 | 0.00 |

venue では、推定 OD の合計は真値の 0.98 倍（平均）で、変動係数は 0.35 だった。
強調の最大値は $f^*$ の最大値の 0.5 倍（中央値）で、両者が同じ程度の大きさなので、推定 OD の合計の揺れがそのまま強調の相対的な重みの揺れになる。
観測した流量の揺れ（`base` の強調の変動係数 0.51、`win` で 0.07）と推定 OD の合計の揺れの両方を除いたときだけ揺れが消える。

学校では、推定 OD の合計は真値の 0.03 倍（平均）で、変動係数は 1.53 だった。
強調の最大値は $f^*$ の最大値の 55 倍（中央値）で、重要度はほぼ強調だけで決まる。
`glob` と `win+glob` は強調を $f^*$ の尺度まで小さくするので、推定 OD の揺れがそのまま見える（`off` と同じ 4.58 前後）。
`odtot` は真値の 3% の OD を約 30 倍にするので、学校では仮説を確かめる材料にならない。

## 発火のあるシナリオ

| シナリオ | `base` | `glob` | `win` | `win+glob` | `off` |
|---|---|---|---|---|---|
| `venue-persist-plateau` の `fire_ri_l1` | 0.96 | 0.81 | 0.67 | 0.63 | 0.17 |
| 同 lift | 0.27 | 0.21 | 0.13 | 0.16 | 0 |
| `venue-worsen-with-diversity-k1-per-report` の `fire_ri_l1` | 2.27 | 2.04 | 1.62 | 1.78 | 1.35 |
| 同 lift | 0.19 | 0.15 | 0.06 | 0.10 | 0 |
| `venue-growth-with-diversity-k1-per-report` の `fire_ri_l1` | 2.33 | 2.36 | 2.41 | 2.38 | 2.21 |
| 同 lift | 0.20 | 0.16 | 0.12 | 0.13 | 0 |
| `school-spread-k1-per-report` の `fire_ri_l1` | 8.84 | 5.06 | 8.45 | 4.63 | 2.81 |
| 同 lift | 0.69 | 0.18 | 0.66 | 0.16 | 0 |
| `venue-surge-ramp4` の lift | 0.18 | 0.14 | 0.12 | 0.12 | 0 |

これらのシナリオの `fire_ri_l1` は揺れの指標にならない。
続く発火の組 29 組のうち 26 組でトリガーの集合が変わっており、重要度が変わるのは正当である。
`school-spread-k1-per-report` では 14 組すべてでトリガーが別の階段に移る。
`win` と `glob` で `fire_ri_l1` が下がった分は、lift が下がった分とほぼ同じで、強調が弱まったことを表す。
トリガーの集合が同じ組だけで比べると、`venue-growth-with-diversity-k1-per-report` は全 arm で 0.11（2 組）、`venue-persist-plateau` は `base` 0.53、`win+glob` 0.45（1 組）だった。

## 発火のあいだの強調の出入り

`onoff-base.txt` に、`base` の発火ごとのトリガーの集合と、各候補パスの扱いを並べた。

- `e_j1_hallA` だけがトリガーの発火では、`e_j1_j2>e_hallA_j2` と `e_j1_hallB>e_hallB_j2>e_hallA_j2` が候補になり、`e_hallA_j2` の B→A に 0.34〜0.62 の強調が乗る。
- `e_hallA_j2` もトリガーになった発火（`venue-persist-plateau` の seed 2・3 の 2 回目、`venue-worsen-*` と `venue-growth-*` の 2 回目以降、`venue-surge-ramp4` の seed 1・3）では、`e_j1_hallA` の候補はすべて `e_hallA_j2` を通り、`e_hallA_j2` の候補はすべて `e_j1_hallA` を通る。除外 (i) ですべての候補が外れ、強調は 0 になる。
- トリガーの集合が同じでも、短い候補 `e_j1_j2>e_hallA_j2` は経路の残容量が 0 になる発火と、ならない発火がある（`venue-persist-plateau` seed 1 で 0.1、次の発火で残容量 0）。残容量は $f^*$ で決まるので、こちらは推定 OD の揺れに左右される。2 本の候補への割当の比が変わるが、`e_hallA_j2` の B→A の強調は残る。

除外 (i) は「迂回先も混雑しており、そこへの誘導は混雑の付け替えになる」ためのもので、`hallA` の前後の 2 辺がともに混雑しているときに強調を出さないのは、この理由に合う。
ただし除外 (i) は辺ごとに判定し、重要度は ADR-0152 から向きごとに出す。
`e_hallA_j2` の混雑が A→B（`hallA` から出る向き）だけで、迂回が使う B→A は空いている場合も強調が消える。向きごとの観測は記録していないので、この場合が起きているかは確かめていない。

## 取りうる方針

1. Forecasting で推定 OD の合計を安定させる。揺れの元はここにあり、venue では合計の変動係数が 0.35、学校では合計が真値の 3% になっている。直せば迂回候補加重を変えずに揺れが減ると見込むが、確かめていない。
2. `win+glob` を入れる。venue の平常時の揺れは 0.42 から 0.04 に減るが、OD 推定が需要を帰属できないときの強調（§11.1.7 が $\max$ を置いた理由）がなくなり、学校では強調がほぼ消える。§11.1.7 の改定が要る。
3. 除外 (i) を向きごとにする。迂回が通る向きがトリガーでなければ候補に残す。トリガーが辺ごとに出るので、向きごとの混雑の判定から決める必要がある。
4. 今のままにする。

## 確かめていないこと

- `win` は 5fa688b の式を `mock` で当てたもので、コミットそのものは回していない。
- 方針 1 で揺れが減るか。
- `e_hallA_j2` の向きごとの混雑。
- 実際の映像での揺れ。

## 再現

```
uv run python experiments/route_importance_stability/detour_emphasis_scale/probe.py 5 base,odtot,glob,win,win+odtot,win+glob,fstar,off venue-steady-noise,school-steady-noise steady 6
uv run python experiments/route_importance_stability/detour_emphasis_scale/probe.py 5 base,glob,win,win+glob,off venue-persist-plateau,venue-worsen-with-diversity-k1-per-report,venue-growth-with-diversity-k1-per-report,school-spread-k1-per-report,venue-surge-ramp4 fires 6
uv run python experiments/route_importance_stability/detour_emphasis_scale/analyze.py steady fires
uv run python experiments/route_importance_stability/detour_emphasis_scale/onoff.py fires base
```

`steady.json`（約 10 MB）はコミットせず、呼び出しごとの記録を除いた `steady-summary.json` を置いた。
