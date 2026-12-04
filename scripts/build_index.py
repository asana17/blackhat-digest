"""summaries/ の front matter から README.md の一覧と topics/*.md を作り直す。

あわせて、サマリがある発表の queue.md の行を処理済み([x])にそろえる。
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SUMMARIES = ROOT / "summaries"
TOPICS = ROOT / "topics"
README = ROOT / "README.md"
QUEUE = ROOT / "queue.md"
START = "<!-- INDEX:START -->"
END = "<!-- INDEX:END -->"

TAGS = {
    "iot": "IoT",
    "automotive": "車載・モビリティ",
    "android": "Android・スマートフォン",
    "embedded": "組み込み・ファームウェア",
    "secure-boot": "セキュアブート",
    "memory-safety": "メモリ安全性",
    "linux": "Linux・OS",
    "cpu-hw": "CPU・ハードウェア",
    "ics": "産業制御・重要インフラ",
    "ai": "AI",
}


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    meta = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip().strip('"')
        if value.startswith("[") and value.endswith("]"):
            value = [v.strip() for v in value[1:-1].split(",") if v.strip()]
        meta[key.strip()] = value
    meta["path"] = path.relative_to(ROOT).as_posix()
    return meta


def row(e, prefix):
    title = e.get("title_ja") or e.get("title", "")
    tags = ", ".join(e.get("tags", []))
    return f"| {e.get('read_date', '')} | {e.get('year', '')} | {e.get('event', '')} | [{title}]({prefix}{e['path']}) | {tags} |"


HEADER = "| 読んだ日 | 年 | イベント | タイトル | タグ |\n|---|---|---|---|---|"


def norm(title):
    return re.sub(r"[^a-z0-9]", "", title.lower())


def sync_queue(entries):
    """サマリがあるのに未処理のままの行を [x] にする(push時の競合で状態が失われた場合の復旧)。"""
    if not QUEUE.exists():
        return
    done = {norm(e.get("title", "")): e["path"] for e in entries if e.get("title")}
    lines = QUEUE.read_text(encoding="utf-8").splitlines()
    fixed = 0
    for i, line in enumerate(lines):
        parts = [p.strip() for p in line.split("|")]
        if line.startswith("- [ ]") and len(parts) >= 3 and norm(parts[2]) in done:
            lines[i] = "- [x]" + line[5:].rstrip() + f" → {done[norm(parts[2])]}"
            fixed += 1
    if fixed:
        QUEUE.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"queue.md の {fixed}行を処理済みにした")


def main():
    entries = [e for e in (parse(p) for p in SUMMARIES.rglob("*.md")) if e]
    entries.sort(key=lambda e: (e.get("read_date", ""), e["path"]), reverse=True)
    sync_queue(entries)

    body = "\n".join([HEADER] + [row(e, "") for e in entries])
    readme = README.read_text(encoding="utf-8")
    readme = re.sub(re.escape(START) + ".*?" + re.escape(END), f"{START}\n{body}\n{END}", readme, flags=re.S)
    README.write_text(readme, encoding="utf-8")

    TOPICS.mkdir(exist_ok=True)
    for tag, label in TAGS.items():
        hits = [e for e in entries if tag in e.get("tags", [])]
        lines = [f"# {label}", "", f"{len(hits)}本", "", HEADER] + [row(e, "../") for e in hits]
        (TOPICS / f"{tag}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    unknown = sorted({t for e in entries for t in e.get("tags", []) if t not in TAGS})
    if unknown:
        print("未定義のタグ:", ", ".join(unknown))
    print(f"{len(entries)}本を索引化")


if __name__ == "__main__":
    main()
