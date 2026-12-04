---
title: "Stagefright: Scary Code in the Heart of Android"
title_ja: "Stagefright: Androidのメディア処理ライブラリの脆弱性"
event: Black Hat USA
year: 2015
tags: [android, memory-safety]
read_date: 2026-12-04
source: https://blackhat.com/docs/us-15/materials/us-15-Drake-Stagefright-Scary-Code-In-The-Heart-Of-Android.pdf
source_type: primary
---

# Stagefright: Androidのメディア処理ライブラリの脆弱性

一言でいうと: Androidの動画・音声処理ライブラリStagefrightにメモリ破壊の脆弱性が多数あった。MMSを受信するだけで遠隔から権限の高いコードを実行できる可能性を示した。

## 背景
- StagefrightはAndroid 2.3以降の標準のメディア処理ライブラリで、C++で書かれている。
- Charlie Millerは2009年にAndroidのメディアプレーヤーをファジングし、mediaserverのクラッシュを得た。スライドは対象が旧エンジンのOpenCOREで、2008年の研究である点を挙げている。
- IntelのBlandaらはメディア処理のファジングツールを公開した。報告のうち7件がセキュリティ問題と認められ、AOSPで修正されたのは3件だった。

## 要点
- Stagefrightはmediaserverという常駐プロセスの中で動く。
- mediaserverはカメラやマイク、ネットワークの権限を持つ。51台の調査では27台でsystemグループにも属していた。
- mediaserverはクラッシュしても自動で再起動する。このため攻撃者は失敗しても何度でも試せる。
- メディアファイルが処理される経路は11以上ある。MMS、ブラウザ、メール、Bluetooth、NFC、SDカードなどが含まれる。
- MMSは受信時に通知を作る段階で自動的に処理される。利用者の操作なしで攻撃できる。
- 脆弱性の多くはMP4の解析での整数オーバーフローとアンダーフローで、ヒープのメモリ破壊につながる。
- 既存の整数オーバーフローの修正には32ビットの掛け算のまま判定する誤りがあり、脆弱性が残っていた。

## 評価
- 1回目の単純なファジングは実機で約1週間行い、約6200件のクラッシュから約20件の固有バグを得た。
- 重要な脆弱性(CVE-2015-1538、CVE-2015-1539)はファジング中のコードレビューで見つかった。
- 2回目はAFLで約3週間行い、重大な脆弱性をさらに5件見つけた。
- CVEは合計7個(CVE-2015-1538、-1539、-3824、-3826、-3827、-3828、-3829)である。
- Android 4.0(ICS)では攻撃が成功し、デモを示した。

## 限界
- スライドはASLR(アドレス配置のランダム化)を唯一の障壁としている。
- ASLRの回避はICSでは完全に、Jelly Bean以降では一部だけできた。
- Jelly Bean以降の攻撃は「理論上可能」としている。

## 対策・その後
- 報告はパッチの形でGoogleに送られ、Googleは4日以内に内部ブランチへ適用した。
- MozillaはFirefox 38で修正し、Blackphoneもバイナリで修正を配布した。
- スライドはGoogleとSamsungが30日周期の更新を始めたことを挙げている。
- Zimperiumは更新の配布を改善する団体を作り、25社以上が参加した。
- スライドは古い端末の多くが修正を受け取れない可能性を指摘している。

## 資料
- スライド: https://blackhat.com/docs/us-15/materials/us-15-Drake-Stagefright-Scary-Code-In-The-Heart-Of-Android.pdf
