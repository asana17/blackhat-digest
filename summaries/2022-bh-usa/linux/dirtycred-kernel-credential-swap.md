---
title: "Cautious! A New Exploitation Method! No Pipe but as Nasty as Dirty Pipe"
title_ja: "DirtyCred: カーネルの権限情報を入れ替える攻撃手法"
event: Black Hat USA
year: 2022
tags: [linux, memory-safety]
read_date: 2026-12-04
source: https://i.blackhat.com/USA-22/Thursday/US-22-Lin-Cautious-A-New-Exploitation-Method.pdf
source_type: primary
---

# DirtyCred: カーネルの権限オブジェクトを入れ替える攻撃手法

一言でいうと: メモリ破壊バグで一般ユーザーの権限オブジェクトを解放し、同じ場所にrootのものを確保させてroot権限を得る手法。

## 背景
- Dirty Pipe(CVE-2022-0847)はLinuxカーネル5.8以降のパイプの仕組みの脆弱性で、権限の低いプロセスが読み取り可能な任意のファイルに書き込める。
- 発表スライドはDirty Pipeの限界としてコンテナから能動的に脱出できないことと汎用的な攻撃手法ではないことを挙げている。
- DirtyCredは他のメモリ破壊バグでもDirty Pipeと同等の権限昇格を可能にする手法として提案された。

## 要点
- 権限情報を書き換えるのではなく、権限オブジェクトそのものをrootのものと入れ替える。
- 入れ替えの対象はプロセスの権限(`cred`)と開いたファイルの権限(`file`)の2種類。
- 入れ替えにはカーネルのメモリ再利用を使う。使用中の権限オブジェクトを解放させ、空いた場所にrootの権限オブジェクトを確保させる。
- rootの権限オブジェクトはsuなどrootで動くプログラムを起動するだけで作られる。
- ファイル版では書き込み権限の確認が済んだ後に `file` を入れ替え、読み取り専用の `/etc/passwd` に書き込ませる。
- データの中身を書き換えないため、スライドはKASLRやCFIを回避する必要がないとしている。

## 評価
- 論文は2019年以降の脆弱性24件で試し、16件で権限昇格に成功した。二重解放の脆弱性は8件すべてで成功した。
- コンテナからの脱出も示した。

## 限界
- 入れ替えのタイミングに成功率が左右される。
- ファイル版で時間を稼ぐ仕組み(userfaultfd、FUSE)が使えない環境がある。

## 対策・その後
- 論文の対策案はrootの権限オブジェクトを別のメモリ領域(vmalloc)に置くこと。試作版の性能低下は最大約7%。
- 実装はGitHub(markakd/DirtyCred)で公開されている。

## 資料
- スライド: https://i.blackhat.com/USA-22/Thursday/US-22-Lin-Cautious-A-New-Exploitation-Method.pdf
- 論文(CCS 2022): https://zplin.me/papers/DirtyCred.pdf
