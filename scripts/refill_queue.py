"""Black Hat の公式 sessions.json から対象分野の発表を探し、queue.md に追加する。

- 資料PDFが公開済みの発表だけを追加する(未公開のものは次回以降に追加される)。
- queue.md と summaries/ にすでにある発表は追加しない。
- queue.md の未処理行でURLが空のものは、PDFが公開されていればURLを補う。
- 新しい発表は queue.md の先頭(最初の ## の前)に、イベントごとの見出し付きで入る。

使い方: python3 scripts/refill_queue.py [--file sessions.json ...]
"""
import datetime
import json
import pathlib
import re
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
QUEUE = ROOT / "queue.md"
SUMMARIES = ROOT / "summaries"

# 対象のトラック
TRACKS = {"Cyber-Physical Systems & IoT", "Hardware / Embedded", "Mobile"}

# タイトルにこれらの語があれば対象にする
KEYWORDS = re.compile(
    r"\b(IoT|firmware|embedded|vehicle|automotive|cars?|CAN bus|ECU|Tesla|charger|"
    r"Android|Pixel|Linux|container|seccomp|eBPF|"
    r"secure boot|UEFI|BIOS|bootloader|boot|TrustZone|TEE|TPM|BMC|"
    r"memory safety|Rust|MTE|CFI|Rowhammer|Spectre|Meltdown|"
    r"router|modem|baseband|Bluetooth|USB|ICS|PLC|SCADA|satellite)\b",
    re.I,
)

EVENTS = {"USA": "bh-usa", "Europe": "bh-eu", "Asia": "bh-asia"}


def candidate_urls():
    """今年と前年の各イベントの sessions.json のURL。"""
    year = datetime.date.today().year
    paths = ["europe", "asia"]
    for y in (year, year - 1):
        yy = str(y)[2:]
        paths += [f"us-{yy}", f"eu-{yy}", f"asia-{yy}"]
    return [f"https://www.blackhat.com/{p}/briefings/schedule/sessions.json" for p in paths]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (blackhat-digest queue refill)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def norm(title):
    return re.sub(r"[^a-z0-9]", "", title.lower())


def pdf_url(session):
    files = session.get("bh_files") or {}
    for key in ("whitepaper", "slides"):
        url = (files.get(key) or {}).get("url", "")
        if url.lower().endswith(".pdf"):
            return urllib.parse.quote(url, safe=":/%")
    return ""


def event_code(program):
    m = re.match(r"Black Hat (USA|Europe|Asia) (\d{4})", program or "")
    if not m:
        return None, None
    return m.group(2), EVENTS[m.group(1)]


def is_target(s):
    if s.get("cancelled") or s.get("format") != "Briefings":
        return False
    if {s.get("track_1"), s.get("track_2")} & TRACKS:
        return True
    return bool(KEYWORDS.search(s.get("title", "")))


def known_titles(queue_text):
    titles = set()
    for line in queue_text.splitlines():
        parts = [p.strip() for p in line.split("|")]
        if line.startswith("- [") and len(parts) >= 3:
            titles.add(norm(parts[2]))
    for p in SUMMARIES.rglob("*.md"):
        m = re.search(r'^title:\s*"?(.*?)"?\s*$', p.read_text(encoding="utf-8"), re.M)
        if m:
            titles.add(norm(m.group(1)))
    return titles


def main(files):
    datasets = [json.loads(pathlib.Path(f).read_text()) for f in files] if files else []
    if not files:
        for url in candidate_urls():
            try:
                datasets.append(fetch(url))
                print("取得:", url)
            except Exception as e:  # 存在しないイベントは 404 になる
                print("取得できず:", url, e)

    # 同じイベントが複数のURLから返ることがあるので program で重複を除く
    sessions = {}
    for d in datasets:
        for s in (d.get("sessions") or {}).values():
            sessions[s.get("id") or (s.get("program"), s.get("title"))] = s

    queue_text = QUEUE.read_text(encoding="utf-8")
    known = known_titles(queue_text)

    # URLが空の未処理行を補う
    by_title = {norm(s.get("title", "")): pdf_url(s) for s in sessions.values()}
    filled = 0
    lines = queue_text.splitlines()
    for i, line in enumerate(lines):
        parts = [p.strip() for p in line.split("|")]
        if line.startswith("- [ ]") and len(parts) == 4 and not parts[3]:
            url = by_title.get(norm(parts[2]), "")
            if url:
                lines[i] = line.rstrip() + " " + url
                filled += 1
    queue_text = "\n".join(lines) + "\n"

    # 新しい発表をイベントごとにまとめる
    new = {}
    for s in sessions.values():
        year, code = event_code(s.get("program"))
        url = pdf_url(s)
        if not code or not url or not is_target(s) or norm(s["title"]) in known:
            continue
        known.add(norm(s["title"]))
        new.setdefault((year, code, s["program"]), []).append(s)

    blocks = []
    today = datetime.date.today().isoformat()
    for (year, code, program), items in sorted(new.items(), reverse=True):
        items.sort(key=lambda s: -int(s.get("featured_session") or 0))
        name = program.replace(" Briefings", "")
        rows = [f"- [ ] {year} | {code} | {s['title'].strip()} | {pdf_url(s)}" for s in items]
        blocks.append(f"## 自動追加: {name}({today})\n\n" + "\n".join(rows) + "\n")

    if blocks:
        idx = queue_text.find("\n## ")
        insert = "\n" + "\n".join(blocks)
        queue_text = queue_text[: idx + 1] + insert.lstrip("\n") + "\n" + queue_text[idx + 1 :] if idx >= 0 else queue_text + insert

    QUEUE.write_text(queue_text, encoding="utf-8")
    print(f"追加 {sum(len(v) for v in new.values())}本、URL補完 {filled}本")


if __name__ == "__main__":
    args = sys.argv[1:]
    main(args[1:] if args[:1] == ["--file"] else [])
