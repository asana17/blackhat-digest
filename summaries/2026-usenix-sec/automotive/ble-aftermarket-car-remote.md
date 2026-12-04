---
title: "BLE Theft Auto: Evaluating the Security of Aftermarket BLE-based Automotive Remote Control Systems"
title_ja: "後付けBLE車両リモコンの安全性評価"
event: USENIX Security
year: 2026
tags: [automotive, iot]
read_date: 2026-12-04
source: https://www.usenix.org/system/files/usenixsecurity26-yu-jerry.pdf
source_type: primary
---

# 後付けBLE車両リモコンの安全性評価

一言でいうと: 販売店などが後付けするBLE(Bluetooth Low Energy)の車両リモコン6製品のうち3製品に重大な脆弱性があった。論文は約140万台が影響を受けると推定した。

## 背景
- スマートフォンで車を解錠・始動するBLEリモコンは、TeslaやRivianなどの自動車メーカーの純正品で普及している。
- 純正品は業界標準(CCC Digital Key)や解析研究で検証されてきた。論文は純正品の主な問題としてペアリングの欠陥と中継攻撃を挙げている。
- 2018年には後付け製品CarLinkBTで全機器共通の鍵が見つかった。論文はこの脆弱性が7年後も残っていることを確認した。

## 要点
- 後付け製品はBLE標準の認証と暗号化を使わず、独自の仕組みをアプリの層で実装している。
- 独自実装の理由は、スマートフォンのBLEのAPIではペアリングの取り消しや共有ができないことにある。
- 後付け製品はダッシュボードの裏で点火やCANバスの配線に直結され、車の純正の防犯機能を迂回する。
- 製品は常にBLEの広告信号を出すため、走行中の車両の調査(ウォードライビング)や公開データベース(WiGLE)で探せる。
- KARRは全機器共通の固定鍵で認証し、暗号化をしていなかった。
- CarLinkはドアが解錠された状態でエンジンが始動するたびにペアリングを受け付けた。この間は近くの誰でも登録できた。
- Rockledgeは暗号鍵を広告信号の値とアプリ内の固定値から作っていた。この分析はアプリの解析だけに基づく。
- 台数はMACアドレスが連番で割り当てられる性質を使って推定した。

## 評価
- サンディエゴの高速道路で4,314台の機器を観測し、販売店が装着するKARRを発見した。
- KARRの観測数はTeslaに次いで多く、Rivianを上回った。Kia、Honda、Toyota、Mazda、Fordの販売店が装着していた。
- 実車(Mazda 3、Toyota Camry)での攻撃距離はKARRが5〜20m、CarLinkが150m未満だった。近くの車内からはその約半分になった。
- 推定台数はKARRが約147万台、CarLinkが約3.2万台である。Rivianの販売数との比較で推定誤差は2.9%だった。
- 走行中のKARR搭載車の47%は未契約の状態で、所有者は装置の存在を知らない可能性がある。

## 限界
- CarLinkで始動できても、純正キーがないとブレーキ操作でエンジンが止まる仕組みや、ハンドルロックが盗難を妨げる場合がある。
- 未契約モードのKARRは駐車中にBLEを止めるため、攻撃は運転者の始動を待つ必要がある。

## 対策・その後
- 研究者はKARRに2025年1月、CarLinkに2025年7月に報告した。KARRについてはNHTSAにも報告した。
- KARRはアプリから固定鍵を削除し、認証済みのWeb APIから取得する方式に変えた。
- KARRは約1年かけて機器ごとの鍵の導入と未契約時のBLE停止をファームウェア更新で行った。
- 多くの機器はBLEしか持たないため、更新は利用者が手作業で行う必要がある。
- 論文は今後の製品に車内での物理操作によるペアリングと携帯回線での更新を求めている。

## 資料
- 論文: https://www.usenix.org/system/files/usenixsecurity26-yu-jerry.pdf
