# 多様性の条件で発火し直す問題と、数えるルートの比較

調査日: 2026-12-09

クールタイム中のキューの起点のルートが多様性しきい値（既定 3）を超えると、即時に発火する（数理 v0 §9.4）。
停滞警戒の計時は組合せ発火が成り立つたびにやり直すので、条件が続くルートは M + δ 分（M は 5 分、δ は発火から次の観測サイクルまで）ごとにキューにそろう。
4 つ以上のルートで条件が続くと、発火のたびに同じルートがまたそろい、M + δ 分ごとに即時に発火し直す。
本書はこれを timeline で再現し、多様性の条件で数えるルートを 4 通りに変えて比べた結果を記録する。
数値はすべて timeline ランナーのシミュレーションの値である。

## 結論

- 多様性の条件では直近の `cooldown_duration_min` 分の間に発火（TRIGGERED）の起点になったルートを数えない（`recent-fire`）。2026-12-10 に、基準を今の時刻から今のクールタイムが始まった時刻に替えた（`overlapping-cooldown`。後の「クールタイムが即時の発火で始まり直す場面」）。同じ日に、最後の発火から `cooldown_duration_min` 分以上たってキューにそろったルートを数える規則に替えた（`late-requeue`。後の「最後の発火から 60 分以上たってキューにそろったルートを数える規則」）。キューに積んだだけでは発火の起点にならない。ルートが最後に発火の起点になった時刻は、検知状態の再発火カウントの `last_fired_at` を使う。設定、proto、検知状態の形は変えない。
- 増え続ける流れで 4 つのルートの条件が続く場面では、140 分の発火の回数が端末 1 台で 16.4 回から 2.4 回に、4 台がずらして報告ごとにサイクルを回すと 17.6 回から 2.4 回になった。端末 1 台との発火の時刻の食い違いは 184 から 16 になった。16 は多様性の条件を外した場合と同じ値である。
- 失うのは、同じルートで混雑が悪化したときに多様性の条件で早く発火していた回である。悪化の場面で、端末 1 台では 10 回中 1 回、4 台では 3 回だった。その回では次の提案が悪化から約 14 分後から約 40 分後（クールタイムの明け）に遅れる。
- 混雑が新しいルートに広がった場面（school、多様性しきい値 3）では、今の規則より 1 分ほど遅いが、クールタイムの途中で即時に発火する。多様性の条件を削除すると、同じ場面で約 33 分遅れる。

## 場面

`devtools/timeline/README.md` のカタログに足した場面を使った。各 10 回である。

| 場面 | 内容 |
| --- | --- |
| `venue-growth-with-diversity-<cadence>` | 20 分から hallA を通る流れが毎分 6% の割合で 140 分増え続け、`e_j1_hallA` に 5 人が立ち止まる。多様性しきい値は既定の 3 |
| `venue-worsen-with-diversity-<cadence>` | 4 倍に上がって続く流れと 5 人の立ち止まりに加えて、52 分から 5 分で流れが 3 倍に、立ち止まる人が 25 人になる。多様性しきい値は 3 |
| `venue-growth-diversity1-<cadence>` | growth で、多様性しきい値を 1 にする |
| `venue-spread-diversity1-<cadence>` | 20 分から hallB を通るルートで、45 分から hallA を通るルートで、流れが 15 分で 4 倍になり 5 人が立ち止まる。多様性しきい値は 1 |
| `school-spread-<cadence>` | school で、20 分から北の階段を上る流れが、45 分から南の階段を下る流れが 15 分で 4 倍になり、それぞれの 1 階と 2 階の間の階段に 5 人が立ち止まる。多様性しきい値は既定の 3 |

`<cadence>` の `k1-per-report` は端末 1 台が 30 秒ごとに報告し、報告ごとにサイクルを回す。
`k4-per-report` は 4 台がずらして報告し、報告ごとにサイクルを回す。
`k4-fixed30` は 4 台で、30 秒ごとにサイクルを回す。

## 比べた規則

| 名前 | キューの起点のルートのうち数えるもの |
| --- | --- |
| `every-route` | すべて（今の規則） |
| `outside-cooldown-start` | クールタイムを始めた発火の時刻（`cooldown_until` − `cooldown_duration_min`）より前に最後に発火したルート |
| `recent-fire` | 直近の `cooldown_duration_min` 分の間に発火していないルート（最初に採った規則） |
| `removed` | なし（多様性の条件の削除） |
| `overlapping-cooldown` | 最後の発火が今のクールタイムが始まった時刻より `cooldown_duration_min` 分以上前のルート（2026-12-10 に採った規則） |
| `restamp` | `recent-fire` と同じ判定で、発火のたびに直近の `cooldown_duration_min` 分の間に発火したルートの `last_fired_at` を発火の時刻に更新する |
| `late-requeue` | キューの事象の `first_fired_at` が、最後の発火から `cooldown_duration_min` 分以上後のルート（2026-12-10 に採った規則） |
| `late-requeue-2m` | `late-requeue` の判定で、`cooldown_duration_min` の代わりに `high_stagnation_duration_min` の 2 倍を使う |
| `quiet-break` | `overlapping-cooldown` の判定のまま、再発火カウントが沈静化でリセットされるときに `last_fired_at` を消す |

## 結果

発火の回数は 1 回あたりの平均、間隔は続けて起きた発火の間隔の最小と中央値（分）、食い違いは `k1-per-report` との発火の時刻の食い違い（10 回の合計）である。

| 場面 | `every-route` | `recent-fire` | `outside-cooldown-start` | `removed` |
| --- | --- | --- | --- | --- |
| growth、k1：回数、間隔 | 16.4、5.5 / 5.5 | 2.4、60.0 / 60.0 | 2.4、60.0 / 60.0 | 2.4、60.0 / 60.0 |
| growth、k4-per-report：回数、間隔、食い違い | 17.6、5.1 / 5.1、184 | 2.4、60.0 / 60.0、16 | 2.4、60.0 / 60.0、16 | 2.4、60.0 / 60.0、16 |
| growth、k4-fixed30：回数、食い違い | 16.5、69 | 2.5、17 | 2.5、17 | 2.5、17 |
| しきい値 1 の growth、k1：回数、間隔 | 34.8、0.5 / 3.5 | 3.0、8.0 / 43.0 | 3.0、8.0 / 43.0 | 2.4、60.0 / 60.0 |
| しきい値 1 の growth、k4-per-report：回数、食い違い | 35.7、299 | 3.0、30 | 3.0、30 | 2.4、16 |
| worsen、k1：悪化から次の発火まで（分） | 14.5（1 回）、38.5〜43.0（9 回） | 38.5〜43.0 | 38.5〜43.0 | 38.5〜43.0 |
| worsen、k4-per-report：同 | 14.0〜14.5（3 回）、38.4〜41.6（7 回） | 38.4〜42.1 | 38.4〜42.1 | 38.4〜42.1 |
| spread、k1：45 分から `e_j1_hallA` を含む発火まで（分、中央値 [範囲]） | 14.0 [11.5〜17.0] | 12.8 [10.0〜15.5] | 12.8 [10.0〜15.5] | 48.8 [44.0〜54.5] |
| spread、k4-per-report：同 | 13.8 [10.1〜21.1] | 14.3 [10.1〜17.0] | 14.3 [10.1〜17.0] | 48.8 [44.1〜54.6] |
| school-spread、k1：回数、45 分から南の辺を含む発火まで（分、中央値 [範囲]） | 5.4、13.8 [12.0〜16.0] | 3.7、15.0 [13.0〜17.0] | 3.9、14.5 [13.0〜17.0] | 2.0、48.3 [45.0〜50.0] |
| school-spread、k4-per-report：回数、同、食い違い | 5.9、13.8 [11.4〜15.5]、59 | 3.8、14.5 [12.9〜17.5]、31 | 4.0、13.9 [12.8〜16.4]、35 | 2.0、47.9 [45.6〜49.2]、16 |

- venue は 7 辺なので、hot path の 4 辺で発火した後に数えられる辺は 3 つしか残らない。多様性しきい値 3 では `recent-fire` と `outside-cooldown-start` は多様性の条件で発火できず、`removed` と同じ結果になる。そのため広がりを、しきい値 1 の venue と、12 辺の school で測った。
- school-spread で `recent-fire` が 3.7 回発火するのは、最初の発火に入らなかった北の階段の辺が数分後にそろって即時に発火する分と、南の混雑への発火と、クールタイムの明けのまとめた発火である（seed 0 では 32.5、36.0、62.0、122.0 分）。
- `recent-fire` と `outside-cooldown-start` は、venue の場面ではすべて同じで、school-spread でも回数が 0.2 回違うだけだった。
  違いは、2 組のルートがどちらも多様性しきい値を超える数だけ条件を満たし続けるときに出る。
  1 組目の発火でクールタイムが始まり、2 組目の即時の発火でクールタイムが始まり直すと、`outside-cooldown-start` は 1 組目を数え直し、2 組の間で M + δ 分ごとに発火を繰り返す。
  `recent-fire` は 1 組目の発火から 60 分たつまで数えない。
  `tests/detection/test_cooldown.py` の `test_routes_of_the_fire_before_the_current_cooldown_still_do_not_count` がこの場合を確かめる。同じ状態を `outside-cooldown-start` に差し替えて通すと、即時に発火した。
- しきい値 1 の growth で `recent-fire` が 3.0 回発火するのは、最初の発火に入らなかった hot path のルートが、クールタイム中に条件を満たして数えられるからである。最短の間隔 8.0 分はこの発火で、その後はクールタイムの明けまで発火しない。
- 食い違いの 16 と 17 は多様性の条件を外した `venue-growth-k4-per-report` と `venue-growth-k4-fixed30`（`experiments/timeline/results/queue-score.md`）と同じ値である。端末ごとの計測の揺れで最初の提案の時刻がずれることから出る。

## 変更の前後

develop（41892ba）とこのブランチで `devtools run-all` と `devtools timeline run-all` を流した。
このブランチの timeline の表は `experiments/timeline/results/queue-diversity.md` にある。
`school-spread-<cadence>` はこの run-all の後に足したので、表にない。このブランチでの値は上の `recent-fire` の列である。

- devtools の 38 シナリオは、判定と結果がすべて同じだった（`compare` の result-changed=0）。
- timeline のうち両方にある 37 シナリオは、指標がすべて同じだった（`compare` で no change）。多様性しきい値を 99 にする growth、worsen、mild の組のほかは既定の 3 のままだが、それらの場面では多様性の条件が成り立たない（続けて発火した場面の間隔はどれも 60 分）。develop で多様性の条件で発火していた 2 つの場面は、名前を変えた。
- 名前を変えた 2 つは、develop の `venue-growth-with-diversity` が 1 回あたり 16.4 回、間隔 5.5 分で発火し、このブランチの `venue-growth-with-diversity-k1-per-report` は 2.4 回、間隔 60 分だった。`venue-worsen-with-diversity` は 2.1 回、最短の間隔 32.5 分から、2.0 回、60 分になった。上の比較の `every-route` と `recent-fire` の値と同じである。

## クールタイムが即時の発火で始まり直す場面

調査日: 2026-12-10

`recent-fire` にも、条件が続くだけでクールタイム中に発火する場合がある。hoakari-root#284 の Lean の証明で見つかった。
1 組目が t0 に発火し、t0 から M + δ 分より短い間をおいて 2 組目が即時に発火すると、t1 からクールタイムが始まり直す。
1 組目は t1 までにまたそろわないのでキューになく、t1 の発火で `last_fired_at` が更新されない。
`recent-fire` は 1 組目を t0 + 60 分から数えるので、t1 から始まったクールタイムの途中で、1 組目の条件が続くだけで即時に発火する。

この場合を測るために、`school-relay-<cadence>` を足した（`devtools/timeline/README.md`）。
北の階段の流れが 20 分から、南の階段の流れが 22 分から毎分 6% の割合で増え続け、それぞれの 1 階と 2 階の間の階段に 5 人が立ち止まる。多様性しきい値は既定の 3 で、各 10 回である。
上の場面にも `recent-fire`、`overlapping-cooldown`、`restamp` を流した。

| 場面 | `recent-fire` | `overlapping-cooldown` | `restamp` |
| --- | --- | --- | --- |
| school-relay、k1：1 回目の発火から約 60 分後に、クールタイム中に条件が続くだけで即時に発火した回 | 6 | 0 | 0 |
| school-relay、k4-per-report：同 | 9 | 0 | 0 |
| school-relay：1 回あたりの発火の回数（k1 / k4-per-report） | 4.8 / 4.9 | 4.8 / 4.9 | 4.8 / 4.9 |
| school-relay、k4-per-report：k1 との食い違い | 49 | 33 | 33 |

- 「条件が続くだけで即時に発火した回」は、前の発火から 60 分たたずに起き、かつその前のいずれかの発火から 60 分以上たってから起きた発火の数（10 回の合計）である。
- `recent-fire` の即時の発火は、t1 から始まったクールタイムが明ける約 1〜5 分前に起きた。seed 4 の k1 では、発火の時刻が 43.5、45.5、48.5、105.5、165.5 分で、`overlapping-cooldown` では 105.5 と 165.5 が 108.5 と 168.5 になる。
- その発火でキューのルートはどれも `last_fired_at` が更新されるので、2 組が 60 分ごとに交互に発火し続けることはなかった。どの回も、その後の発火の間隔は 60 分だった。
- 食い違いの 33 は、各ルートの最初の発火の時刻が端末の構成でずれることから出る。`recent-fire` の 49 との差は、上の即時の発火の時刻が t1 − t0 で決まり、t1 − t0 が端末の構成で変わることから出る。
- 上の growth、worsen、しきい値 1 の growth、spread、school-spread の場面では、3 つの規則で発火の時刻がすべて同じだった。
- `overlapping-cooldown` と `restamp` はどの場面でも発火の時刻が同じだった。`restamp` は `last_fired_at` を実際の発火と違う時刻にし、3 組目の即時の発火でクールタイムがもう一度始まり直すと、更新した時刻から 60 分で 1 組目をそのクールタイムの途中から数える。測った場面にはこの場合がなかった。

`overlapping-cooldown` を採った（ADR-0146）。数えるルートは今のクールタイムが始まった時刻と `last_fired_at` だけで決まり、どちらも発火でしか変わらないので、クールタイムの途中で変わらない。

同じ変更で、devtools の 38 シナリオは判定と結果がすべて同じだった（`compare after-diversity after-chain-fix` の result-changed=0）。

## 前の発火の起点と新しいルートが同時に混む場面

調査日: 2026-12-10

`overlapping-cooldown` は、即時の発火でクールタイムが始まり直すと、その前の発火の起点のルートを、最後の発火から 60 分以上たっていても今のクールタイムが明けるまで数えない。
そのため、前の発火の起点のルートと新しいルートが同時に混み始めると、`recent-fire` より遅く発火する場合がある。
これを測るために `school-simultaneous-spread-<cadence>` を足した（`devtools/timeline/README.md`）。多様性しきい値は既定の 3 で、各 10 回である。

1. 約 28 分に `e_north_stairs_f1_2` を起点に発火する（t0）。北の流れと立ち止まりは 31 分で止む。
2. 約 70 分に南の階段の 4 つ以上の辺がそろい、即時に発火する（t1）。t1 からクールタイムが始まり直す。
3. 85 分から `e_north_stairs_f1_2` がまた混み、同時に `e_north_stairs_f2_3`、`f3_4`、`f4_5` が混み始める。

`e_north_stairs_f1_2` が 85 分以降にキューにそろったのは、どの回も最後の発火（t0）から 62.5 分以上たってからだった。一方、今のクールタイムは t1 に始まり、t1 の時点では t0 から 60 分たっていない。
`overlapping-cooldown` は新しい 3 辺だけを数えてしきい値の 3 を超えず、`recent-fire` は `e_north_stairs_f1_2` を足して 4 辺を数え、即時に発火する。

どの回でも、t1 の発火は多様性の条件による発火で、その起点に `e_north_stairs_f1_2` は入らなかった。
2 つの規則を同じ seed で流し、判定が初めて分かれたサイクルを見ると、`recent-fire` が `e_north_stairs_f1_2` を起点に含めて多様性の条件で発火し、`overlapping-cooldown` はキューに積んだ。分かれた回は k1 で 10 回中 7 回、k4-per-report で 10 回中 10 回だった。

| 場面 | `recent-fire` | `overlapping-cooldown` |
| --- | --- | --- |
| k1：85 分から北の辺を含む発火まで（分、中央値 [範囲]） | 13.0 [10.5〜46.0] | 43.8 [12.5〜51.0] |
| k1：クールタイムの明けまで発火しなかった回 | 2（seed 4、5） | 6（seed 1、3、4、5、8、9） |
| k4-per-report：同じ発火まで（分、中央値 [範囲]） | 12.3 [10.2〜14.4] | 14.9 [12.4〜46.0] |
| k4-per-report：クールタイムの明けまで発火しなかった回 | 0 | 4（seed 3、4、8、9） |
| k4-per-report：k1 との食い違い | 26 | 26 |
| 1 回あたりの発火の回数（k1 / k4-per-report） | 3.0 / 3.0 | 3.0 / 3.0 |
| t1 と 85 分以降の最初の発火のほかの、多様性の条件による発火 | 0 | 0 |

- `overlapping-cooldown` だけが遅れた回（k1 の seed 1、3、8、9、k4-per-report の seed 3、4、8、9）では、遅れは `recent-fire` より 28〜41 分長かった。たとえば k1 の seed 8 では、`recent-fire` が 95.5 分、`overlapping-cooldown` が t1（76.0 分）のクールタイムが明ける 136.0 分に発火した。
- 残りの回で `overlapping-cooldown` も早く発火したのは、t1 の発火に入らなかった南の辺が後からキューにそろい、新しい北の 3 辺と合わせて 4 辺になったからである。この場合の差は 0〜3.5 分だった。南の辺が t1 の発火に入るかは端末の構成で変わるので、k1 と k4-per-report で遅れる seed が違う。
- k1 の seed 4、5 では `e_north_stairs_f4_5` がクールタイムの明けまでキューにそろわず、どちらの規則も多様性の条件で発火しなかった。
- 遅れるのは、新しいルートの数だけではしきい値を超えず、前の発火の起点のルートを足すと超えるときである。遅れはクールタイムの明けまでなので、t1 + 60 分から混み始めた時刻を引いた値を超えない。2 つの規則の差は t1 − t0 を超えない。
- P2 には、条件が続くだけでクールタイム中に発火した回を数える。この場面ではどちらの規則も 0 回だった。`recent-fire` の 85 分以降の即時の発火は、31 分に止んだ条件が 85 分からまた成り立ったことへの応答なので、P2 の違反には数えない。
- 食い違いの 26 はどちらの規則でも同じだった。ただし食い違いの数はずれの大きさによらず 1 つの発火を 1 と数える。85 分以降の発火が k1 と k4-per-report で約 30 分ずれた seed は、`overlapping-cooldown` では seed 1 と 5（k1 で 130.0 分と 130.5 分、k4-per-report で 98.1 分と 99.6 分）、`recent-fire` では seed 4 と 5（k1 で 131.0 分と 130.5 分、k4-per-report で 97.2 分と 96.1 分）だった。
- 測る時間は 145 分までで、85 分以降の発火で始まったクールタイムが明ける前に終わる。P2 の 0 回はその後の発火を含まない。

## 最後の発火から 60 分以上たってキューにそろったルートを数える規則

調査日: 2026-12-10

`overlapping-cooldown` の遅れをなくすために、設定を増やさない規則を 3 つ比べた（上の「比べた規則」の `late-requeue`、`late-requeue-2m`、`quiet-break`）。
どれも、前の発火の起点のルートを、条件が続くだけなら数えず、条件がいったん成り立たなくなってからまた成り立ったなら数えることをねらう。

条件が続くルートは、最後の発火から M + δ 分でまたキューに入る。
`_merge_into_queue` は同じルートの事象の `first_fired_at` を変えないので、次の発火まで、そのルートの事象の `first_fired_at` は最後の発火から M + δ 分後のままである。
`late-requeue` はこのルートを数えない。
最後の発火から `cooldown_duration_min` 分の間に組合せ発火もパンクも成り立たなかったルートだけを、また成り立ってキューに入った時点から数える。
数えるかどうかはキューに入った時点の `first_fired_at` と、発火でしか変わらない `last_fired_at` で決まるので、キューに入った後は次の発火まで変わらない。

各 10 回である。食い違いの数は timeline の `summary.md` の値である。
食い違いの大きさは `analyze.py` で数え、k4-per-report と k1 の各発火から相手の最も近い発火までの差のうち 1 分を超えるものの合計と最大（分）とする。

| 場面 | `recent-fire` | `overlapping-cooldown` | `late-requeue` | `late-requeue-2m` | `quiet-break` |
| --- | --- | --- | --- | --- | --- |
| school-relay：条件が続くルートを数えて即時に発火した回（k1 / k4-per-report） | 6 / 9 | 0 / 0 | 0 / 0 | 0 / 1 | 0 / 0 |
| school-relay、k4-per-report：k1 との食い違いの数 | 49 | 33 | 33 | 37 | 33 |
| school-relay、k4-per-report：食い違いの大きさの合計、最大 | 114.8、4.6 | 69.2、4.1 | 69.2、4.1 | 143.2、53.0 | 69.2、4.1 |
| school-simultaneous-spread、k1：85 分から北の辺を含む発火まで（分、中央値 [範囲]） | 13.0 [10.5〜46.0] | 43.8 [12.5〜51.0] | 13.0 [10.5〜46.0] | 13.0 [10.5〜46.0] | 13.0 [10.5〜46.0] |
| school-simultaneous-spread、k1：クールタイムの明けまで発火しなかった回 | 2 | 6 | 2 | 2 | 2 |
| school-simultaneous-spread、k4-per-report：85 分から北の辺を含む発火まで | 12.3 [10.2〜14.4] | 14.9 [12.4〜46.0] | 12.3 [10.2〜14.4] | 12.3 [10.2〜14.4] | 12.3 [10.2〜14.4] |
| school-simultaneous-spread、k4-per-report：クールタイムの明けまで発火しなかった回 | 0 | 4 | 0 | 0 | 0 |
| school-simultaneous-spread、k4-per-report：k1 との食い違いの数、大きさの合計、最大 | 26、170.2、34.4 | 26、175.5、31.9 | 26、170.2、34.4 | 26、170.2、34.4 | 26、170.2、34.4 |

- school-simultaneous-spread では、3 つの規則とも発火の時刻が `recent-fire` とすべて同じだった。`e_north_stairs_f1_2` は、どの回も最後の発火から 62.5 分以上たってキューに入るので、`late-requeue` はこれを数える。
- school-relay では、`late-requeue` と `quiet-break` は発火の時刻が `overlapping-cooldown` とすべて同じだった。
- `late-requeue-2m` は、school-relay の k4-per-report の seed 4 で、55.5 分に多様性の条件で発火した。`overlapping-cooldown` は 47.75 分の発火で始まったクールタイムが明けるまで発火せず、次の発火は 107.75 分である。55.5 分の発火には 45.25 分と 47.75 分の発火の起点の辺が入った。流れが増え続ける場面でも、最後の発火から 10 分を超えてキューに入る辺があった。
- `late-requeue` は、timeline の残りの場面（growth、worsen、mild、しきい値 1 の growth と spread、school-spread、平常時と雑音の場面を含む）を流し、数えるルートが `overlapping-cooldown` と違ったサイクルは 1 つもなかった。発火の時刻は `overlapping-cooldown` と同じである。
- `quiet-break` は測った場面では `late-requeue` と同じだったが、採らなかった。沈静化はサイクルの数で数えるので、4 台がずらして報告すると 1 台のときの約 4 分の 1 の時間で `last_fired_at` が消え、条件が同じでも端末の構成で数えるルートが変わる。また、`last_fired_at` を実際の発火と違う値にするので、ADR-0146 が F 案を採らなかったのと同じ理由で再発火カウントの意味が変わる。
- `late-requeue` は、ルートが最後の発火から 60 分たたずにまたキューに入ると、そのクールタイムが明けるまで数えない。`overlapping-cooldown` と同じ振る舞いで、`recent-fire` は最後の発火から 60 分たてば数えるので、この場合だけ `recent-fire` より遅い。差は、今のクールタイムが始まった時刻とそのルートの最後の発火の時刻の差を超えない。測った場面にはこの場合がなかった。

### クールタイム 10 分

`late-requeue` が条件の続くルートを数えないのは、そのルートが最後の発火から M + δ 分でキューに入り、それが `cooldown_duration_min` 分より短いからである。
`cooldown_duration_min` の下限 10 分では、その差は 4.5 分になる。
school-relay と school-spread の `cooldown_duration_min` を 10 分にして（`--cooldown 10`）、`overlapping-cooldown` と `late-requeue` を比べた。

| 場面 | `overlapping-cooldown` | `late-requeue` |
| --- | --- | --- |
| school-relay：1 回あたりの発火の回数（k1 / k4-per-report） | 12.9 / 13.5 | 12.9 / 13.6 |
| school-relay、k4-per-report：k1 との食い違いの数 | 86 | 107 |
| school-relay、k4-per-report：食い違いの大きさの合計、最大 | 268.1、10.4 | 335.1、10.4 |
| school-spread、k4-per-report：k1 との食い違いの数 | 66 | 66 |

- 発火の時刻が違ったのは school-relay の k4-per-report の seed 4 だけだった。`late-requeue` は 55.5 分に多様性の条件で発火し、`overlapping-cooldown` は 57.75 分（47.75 分に始まったクールタイムの明け）に発火した。その後の発火は 10 分ごとで、どちらも 2.25 分ずれたままである。
- 55.5 分の発火で数えた `e_entrance_hall_f1` は 45.25 分に発火し、55.25 分以降にキューに入った。最後の発火から M + δ 分（約 5.1 分）では組合せ発火が成り立たなかった。
  `detect_metric_triggers` の結果を記録して流し直すと、この辺では (a).2 の判定が 46.5〜47.375 分と 50.0〜50.375 分に成り立たず、停滞警戒の計時を 47.5 分と 50.5 分にやり直していた。55.5 分の組合せ発火は 50.5 分から M 分後である。
- クールタイムが 10 分のとき `late-requeue` の幅は `late-requeue-2m` と同じ 10 分になり、60 分のクールタイムで `late-requeue-2m` が条件の続くルートを数えたのと同じ seed の同じ 55.5 分に発火した。
- `overlapping-cooldown` が数えないルートを `late-requeue` が数えて早く発火しても、`overlapping-cooldown` でもクールタイムの明けにキューをまとめて発火するので、早まる幅は、今のクールタイムが始まった時刻とそのルートの最後の発火の時刻の差を超えない。この seed では差は 2.5 分（47.75 − 45.25）で、早まったのは 2.25 分だった。
- 食い違いが増えた 21 はこの seed のものである。k1 は 58.5 分から、k4-per-report は 55.5 分から 10 分ごとに発火したので、55.5 分以降の発火（k1 の 10 と k4-per-report の 11）がどれも組めなくなった。
- k1 の seed 4 でも `late-requeue` は `e_entrance_hall_f1` を数えたが、しきい値を超えず、発火の時刻は変わらなかった。

## 再実行

```sh
uv run python experiments/diversity_refire/compare.py <rule> --prefix <scenario> [--prefix ...]
```

`<rule>` は上の 9 つの名前である。
`compare.py` は Detection の `_diverse_queue_edges` を差し替えて timeline の場面を回し、`_devout/diversity_refire/<rule>/` に各回の記録と `summary.md` を書く。`restamp` は再発火カウントの更新も差し替える。
2026-12-10 の表は `--out _devout/diversity_refire_chain` で流した。
「最後の発火から 60 分以上たってキューにそろったルートを数える規則」の表は `--out _devout/rehold` で流し、クールタイム 10 分の表は `--cooldown 10 --out _devout/rehold-t10` で流した。
`late-requeue` は、数えるルートが `overlapping-cooldown` と違ったサイクルを `counted-beyond-current.log` に書く。
記録があれば読み直す。

食い違いの大きさは次で数える。

```sh
uv run python experiments/diversity_refire/analyze.py --out _devout/rehold --rule <rule> --scenario <scenario> [--cooldown 10]
```
