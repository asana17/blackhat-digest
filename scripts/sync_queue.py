"""サマリがあるのに queue.md で未処理([ ])のままの行を処理済み([x])にそろえる。

push時の競合で queue.md の状態が失われた場合の復旧用。サマリの title と queue.md のタイトルで照合する。
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SUMMARIES = ROOT / "summaries"
QUEUE = ROOT / "queue.md"


def norm(title):
    return re.sub(r"[^a-z0-9]", "", title.lower())


def main():
    done = {}
    for p in SUMMARIES.rglob("*.md"):
        m = re.search(r'^title:\s*"?(.*?)"?\s*$', p.read_text(encoding="utf-8"), re.M)
        if m:
            done[norm(m.group(1))] = p.relative_to(ROOT).as_posix()

    lines = QUEUE.read_text(encoding="utf-8").splitlines()
    fixed = 0
    for i, line in enumerate(lines):
        parts = [x.strip() for x in line.split("|")]
        if not line.startswith("- [ ]") or len(parts) < 3:
            continue
        m = re.match(r"^\[(.*)\]\(.*\)$", parts[2])
        title = m.group(1) if m else parts[2]
        if norm(title) in done:
            path = done[norm(title)]
            lines[i] = "- [x]" + line[5:].rstrip() + f" → [{path}]({path})"
            fixed += 1
    if fixed:
        QUEUE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"サマリ{len(done)}本、queue.md を{fixed}行修正")


if __name__ == "__main__":
    main()
