"""Validate units.csv and derive a chapter dashboard without external dependencies."""
import csv
import sys
from pathlib import Path
from itertools import groupby

with open("editorial/units.csv", encoding="utf8") as stream:
    units = list(csv.DictReader(stream))
assert len(units) == len({u["id"] for u in units}) == 245
pages = [int(u["pdf_start"]) for u in units]
assert pages == sorted(pages) and 1 <= min(pages) <= max(pages) <= 673
for u in units:
    key, state = u["id"], u["status"]
    assert state in ("todo", "draft", "technical", "edited", "ready"), key
    assert u["visual"] in ("todo", "draft", "verified", "text"), key
    if state != "todo":
        assert u["draft_id"].strip(), key
        assert u["visual"] != "todo", key
        group, number = key.rsplit("-", 1)
        page = Path("fa", group, number+".md") if group.isdigit() else Path("fa", group+".md")
        assert page.is_file(), key
    if u["visual"]=="text":
        assert key.startswith("preface-") and key!="preface-02", key
    elif state!="todo":
        figure = Path("figures", key+".png")
        import os
        link = Path(os.path.relpath(figure, page.parent)).as_posix()
        assert figure.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), key
        assert any(line.startswith("![") and line.index("]") > 2 and line.endswith(f"]({link})")
                   for line in page.read_text().splitlines() if "](" in line), key
    if state in ("technical", "edited", "ready"):
        assert u["review"].strip(), key
    if state == "ready":
        assert u["visual"] in ("verified","text"), key

rows = ["# پیشرفت بر اساس فهرست ویرایش دوم", "",
        "هر مدخل از تیتر تا تیتر بعدی را در بر می‌گیرد. مدخل‌ها طول یکسان ندارند. شمارش آن‌ها درصد صفحات ترجمه‌شده نیست.",
        "", "|بخش|آغاز در PDF|مدخل‌ها|دارای ترجمه|دارای نمودار|تأیید نهایی|", "|---|---:|---:|---:|---:|---:|"]
def report(group, name):
    translated = sum(u["status"] != "todo" for u in group)
    illustrated = sum(u["visual"] in ("draft","verified") for u in group)
    ready = sum(u["status"] == "ready" for u in group)
    rows.append(f'|{name}|{group[0]["pdf_start"]}|{len(group)}|{translated}|{illustrated}|{ready}|')

for _, items in groupby(units, lambda u: u["id"].rsplit("-", 1)[0]):
    group = list(items)
    report(group, group[0]["title"])
report(units, "مجموع")
target = Path("editorial/PROGRESS.md")
output = '<div dir="rtl" align="right">\n\n' + "\n".join(rows) + "\n\n</div>\n"
if "--check" in sys.argv:
    assert target.read_text() == output, "Run python tools/progress.py"
else:
    target.write_text(output)

with open("editorial/terms.csv", encoding="utf8") as stream:
    terms = list(csv.DictReader(stream))
assert len({t["term"].strip().casefold() for t in terms}) == len(terms)
ids = {u["id"] for u in units}
for term in terms:
    assert term["term"].strip() and term["fa_hint"].strip()
    assert term["first_unit"] in ids or (term["status"] == "proposed" and not term["first_unit"]), term

import re
from rtl import render
for page in Path('fa').rglob('*.md'):
    if page.name == "README.md": continue
    assert render(page.read_text()) == page.read_text(), page
refs = Path('fa/01/references.md').read_text()
assert list(map(int,re.findall(r'^\[(\d+)\]',refs,re.M)))==list(range(1,63))

images = [str((p.parent / src).resolve()) for p in Path('fa').rglob('*.md')
          for src in re.findall(r'^!\[.*?\]\(([^)]+)\)',p.read_text(),re.M)]
assert set(images)=={str(p.resolve()) for p in Path('figures').glob('*.png')}

refs4 = Path('fa/04/references.md').read_text()
assert list(map(int, re.findall(r'^\[(\d+)\]', refs4, re.M))) == list(range(1, 105))

for chapter, count in ((5, 52), (6, 65), (7, 33), (8, 87)):
    refs = Path(f'fa/{chapter:02}/references.md').read_text()
    assert list(map(int, re.findall(r'^\[(\d+)\]', refs, re.M))) == list(range(1, count + 1)), chapter
