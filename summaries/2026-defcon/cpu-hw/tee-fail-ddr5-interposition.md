---
title: "TEE.fail: Breaking Trusted Execution Environments via DDR5 Memory Bus Interposition"
title_ja: "TEE.fail: DDR5メモリバスの盗聴によるTEEの破り方"
event: DEF CON
year: 2026
tags: [cpu-hw]
read_date: 2026-12-04
source: https://media.defcon.org/DEF%20CON%2034/DEF%20CON%2034%20presentations/DEF%20CON%2034%20-%20Daniel%20Genkin%2C%20Jalen%20Chuang%20-%20TEE.fail%20Breaking%20Trusted%20Execution%20Environments%20via%20DDR5%20Memory%20Bus%20Interposition%20-%20TEEFail%20v1.pdf
source_type: primary
---

# TEE.fail: DDR5メモリバスの盗聴によるTEEの破り方

一言でいうと: 1000ドル未満の機材でDDR5のメモリバスを盗聴し、Intel SGX/TDXの証明鍵とAMD SEV-SNP内の署名鍵を取り出した。

## 背景
- TEE(信頼できる実行環境)はOSや管理者を信用しなくても、データの秘密と完全性をCPUが守る仕組みである。
- 旧来のPC向けSGXはメモリの完全性検査と再送防止を持っていたが、保護できるメモリは最大512MBだった。
- サーバー向けのSGX、TDX、SEV-SNPは同じ平文が同じ暗号文になる決定的な暗号化(AES-XTS)を使い、完全性検査を持たない。
- WireTapとBattering RAMはDDR4のバス盗聴でSGXやSEVを破った。論文はDDR5でしか動かない最新のTEEがその対象外だった点を挙げている。

## 要点
- DDR5のメモリモジュールは1枚に独立した2チャネルを持つため、1チャネルの盗聴に必要な入力はDDR4の約半分(68本)で済む。
- 中古の業務用ロジックアナライザとメモリの中継基板を組み合わせ、盗聴機材を1000ドル未満で作った。
- メモリ速度は3200 MT/sまで下げられ、この設定はTEEの証明状態に影響しない。
- 決定的な暗号化のため、暗号文の一致から秘密データの値を推定できる。
- OSを改変して狙ったデータを盗聴中のチャネルに置き、ページ権限の操作でTEEの実行を狙った位置で止めた。
- SGXとTDXの証明はどちらもIntel署名の1つのエンクレーブ(PCE)の鍵(PCK)に依存する。
- PCEのECDSA署名で使われる乱数を暗号文から復元し、PCKを取り出した。

## 評価
- 対象は第5世代Xeon Scalable(SGX、TDX)とZen 5 EPYC(SEV-SNP)である。
- 最新の状態(UpToDate)の機器からPCKを取り出し、TEEを使わずに正規と判定される証明を作った。
- PCKの取り出しは対応表の作成に約2分、署名の観測に約13分かかった。
- 暗号文を隠す機能を有効にしたSEV-SNPで、OpenSSLのECDSA署名鍵を約90分の観測で取り出した。
- 応用としてBuilderNet(Ethereum)、Phala NetworkのdstackとNVIDIAのGPU証明、Secret Networkの主鍵を破った。

## 限界
- 盗聴できるのは1チャネルだけで、OSの改変と機器への物理的な接続が必要である。

## 対策・その後
- 研究者は2025年4月にIntel、6月にNVIDIA、8月にAMDへ報告した。
- 発表スライドによるとIntelとAMDは物理攻撃を保護範囲外としている。
- 論文によるとIntelは現行CPUの暗号化エンジンをマイクロコードで更新できないとしている。
- スライドはハードウェアでの対策の時期を2029年以降としている。
- 論文はデータへの乱数の付加、CPUの許可リスト、設置場所の検証を対策案に挙げている。

## 資料
- スライド: https://media.defcon.org/DEF%20CON%2034/DEF%20CON%2034%20presentations/DEF%20CON%2034%20-%20Daniel%20Genkin%2C%20Jalen%20Chuang%20-%20TEE.fail%20Breaking%20Trusted%20Execution%20Environments%20via%20DDR5%20Memory%20Bus%20Interposition%20-%20TEEFail%20v1.pdf
- 論文: https://tee.fail/files/paper.pdf
