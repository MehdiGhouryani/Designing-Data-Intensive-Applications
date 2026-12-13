"""Validate units.csv and derive a chapter dashboard without external dependencies."""
import csv
import sys
from pathlib import Path
from itertools import groupby

with open("units.csv", encoding="utf8") as stream:
    units = list(csv.DictReader(stream))
assert len(units) == len({u["id"] for u in units}) == 245
pages = [int(u["pdf_start"]) for u in units]
assert pages == sorted(pages) and 1 <= min(pages) <= max(pages) <= 673
for u in units:
    key, state = u["id"], u["status"]
    assert state in ("todo", "draft", "technical", "edited", "ready"), key
    assert u["visual"] in ("todo", "draft", "verified"), key
    if state != "todo":
        assert u["draft_id"].strip(), key
    if state in ("technical", "edited", "ready"):
        assert u["review"].strip(), key
    if state == "ready":
        assert u["visual"] == "verified", key

rows = ["# پیشرفت بر اساس فهرست ویرایش دوم", "",
        "هر مدخل از تیتر تا تیتر بعدی را در بر می‌گیرد. مدخل‌ها طول یکسان ندارند. شمارش آن‌ها درصد صفحات ترجمه‌شده نیست.",
        "", "|بخش|آغاز در PDF|مدخل‌ها|دارای ترجمه|آمادهٔ انتشار|", "|---|---:|---:|---:|---:|"]
def report(group, name):
    translated = sum(u["status"] != "todo" for u in group)
    ready = sum(u["status"] == "ready" for u in group)
    rows.append(f'|{name}|{group[0]["pdf_start"]}|{len(group)}|{translated}|{ready}|')

for _, items in groupby(units, lambda u: u["id"].rsplit("-", 1)[0]):
    group = list(items)
    report(group, group[0]["title"])
report(units, "مجموع")
target = Path("PROGRESS.md")
output = "\n".join(rows) + "\n"
if "--check" in sys.argv:
    assert target.read_text() == output, "Run python tools/progress.py"
else:
    target.write_text(output)

with open("terms.csv", encoding="utf8") as stream:
    terms = list(csv.DictReader(stream))
assert len({t["term"].strip().casefold() for t in terms}) == len(terms)
ids = {u["id"] for u in units}
for term in terms:
    assert term["term"].strip() and term["fa_hint"].strip()
    assert term["first_unit"] in ids or (term["status"] == "proposed" and not term["first_unit"]), term
