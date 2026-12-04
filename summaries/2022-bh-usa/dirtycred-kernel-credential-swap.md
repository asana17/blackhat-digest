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

# DirtyCred: カーネルの権限情報を入れ替える攻撃手法

一言でいうと: ヒープのメモリ破壊バグで一般ユーザーの権限オブジェクトを解放し、空いた場所にroot用のオブジェクトを確保させる。データを書き換えずに権限昇格できる。

## 背景
Dirty Pipe(CVE-2022-0847)はデータのみで成立する強力なバグだった。ただしパイプ機構に固有で、他のバグに応用できない。DirtyCredは任意のヒープバグをDirty Pipe相当に引き上げる手法である。

## 手法・攻撃の流れ
対象は2種類のオブジェクトである。
- `struct cred`: プロセスの権限。専用キャッシュ `cred_jar` に置かれる。
- `struct file`: 開いたファイルの権限(`f_mode`、`f_cred`)。専用キャッシュ `filp` に置かれる。

### 1. 使用中の権限オブジェクトを解放する
多くのバグは汎用キャッシュ(`kmalloc-*`)で起きる。そこでバグの能力を「権限オブジェクトの解放」に変換する。
- 範囲外書き込み・UAF書き込みの場合: 権限オブジェクトへのポインタを持つ別のオブジェクトを使う。ポインタの一部を書き換え、参照カウントを狂わせる。そのオブジェクトの解放時に権限オブジェクトも解放される。
- 二重解放の場合: 同じオブジェクトへの参照を2つ持つ。片方で解放した後、同じキャッシュの残りも解放してページごとバディアロケータに返す。そのページを `cred_jar` に再利用させる(クロスキャッシュ攻撃)。最後に残った参照から解放する。

### 2. 空いた場所に特権オブジェクトを確保させる
- ユーザー空間から: rootのSUIDプログラム(su、sudo、mount、pkexecなど)を実行する。
- カーネル空間から: workqueueのワーカー生成やusermode helper(modprobe)でカーネルスレッドを作らせる。
- ファイルの場合: `/etc/passwd` を `O_RDONLY` で開く。

### 3. ファイル入れ替えの時間を稼ぐ
ダミーファイルを `O_RDWR` で開いて書き込む。`vfs_writev` が `FMODE_WRITE` を確認した後、実際の書き込みの前に `file` を入れ替える。書き込み先が `/etc/passwd` に変わる。
- v4.13より前: `import_iovec` でuserfaultfdにより停止できた。v4.13で `import_iovec` がチェックの前に移り使えなくなった。
- v4.13以降: `generic_perform_write` で、ユーザーバッファのページフォルトを使って停止する。
- userfaultfdが使えない場合: ext4では `generic_perform_write` の前に `inode_lock` を取る。別スレッドで4GBを書き込むと、HDDでは数十秒ロックを保持できる。

## 評価
- 2019年以降の実在CVE 24件を対象にした。KASLR、SMEP/SMAP、CFI、KPTIを有効にした5.15系カーネルを想定した。
- 16件で権限昇格に成功した(範囲外書き込み・UAF 8件、二重解放 8件)。二重解放は全件成功した。
- 失敗の多くは、vmalloc領域を壊す範囲外書き込みや、重要でないフィールドしか触れないUAFだった。
- コンテナ脱出: cred入れ替えで `SYS_ADMIN` を得た後、cgroupの `release_agent` でホスト上のコマンドを実行する。

## 対策・その後
- 根本原因は、オブジェクトの分離が型単位で、権限単位ではないことである。
- 対策案: UIDが `GLOBAL_ROOT_UID` のcredと書き込み可能なfileをvmalloc領域に確保する。一般用はダイレクトマップ領域に残す。仮想アドレス領域が分かれるため、クロスキャッシュ攻撃が成立しなくなる。
- Linux 5.16.15で試作した。性能低下の多くは±2%程度だった。最大はファイル作成で7.17%、削除で4.25%だった。
- 実装はGitHub(markakd/DirtyCred)で公開されている。

## 資料
- スライド: https://i.blackhat.com/USA-22/Thursday/US-22-Lin-Cautious-A-New-Exploitation-Method.pdf
- 論文(CCS 2022): https://zplin.me/papers/DirtyCred.pdf
