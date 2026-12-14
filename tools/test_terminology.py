"""Validate first-use Persian/English terminology entries in the working glossary."""
from __future__ import annotations

import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def unit_path(unit_id: str) -> Path:
    if unit_id.startswith("preface-"):
        return ROOT / "fa" / "preface.md"
    chapter, page = unit_id.split("-", 1)
    return ROOT / "fa" / chapter / f"{page}.md"


class FirstUseTerminology(unittest.TestCase):
    def test_curated_first_uses_are_bilingual_and_ordered(self) -> None:
        terms = [row for row in read_csv(ROOT / "editorial" / "terms.csv")
                 if row.get("fa_term", "").strip()]
        units = {row["id"] for row in read_csv(ROOT / "editorial" / "units.csv")}
        self.assertGreater(len(terms), 0)

        failures: list[str] = []
        for row in terms:
            name = row["term"].strip()
            fa_term = row["fa_term"].strip()
            first_unit = row["first_unit"].strip()
            if first_unit not in units:
                failures.append(f"{name}: unknown first_unit {first_unit}")
                continue

            path = unit_path(first_unit)
            if not path.is_file():
                failures.append(f"{name}: missing unit file {path.relative_to(ROOT)}")
                continue

            content = path.read_text(encoding="utf-8")
            blocks = [block for block in re.split(r"\\n\\s*\\n", content) if block.strip()]
            pattern = re.compile(r"(?<![A-Za-z0-9])" + re.escape(name) + r"(?![A-Za-z0-9])", re.I)
            matching = []
            for block in blocks:
                english = pattern.search(block)
                persian = block.find(fa_term)
                if english and persian >= 0:
                    matching.append((persian, english.start()))
            if not matching:
                failures.append(f"{name}: {fa_term!r} and English term are not in the same block in {first_unit}")
            elif not any(fa_pos < en_pos for fa_pos, en_pos in matching):
                failures.append(f"{name}: Persian equivalent must precede English in {first_unit}")

        self.assertEqual([], failures, "\\n".join(failures))


if __name__ == "__main__":
    unittest.main()
