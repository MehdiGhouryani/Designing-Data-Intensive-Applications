"""Regression tests for reversible RTL/LTR Markdown rendering."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.rtl import render


class MarkdownDirectionTests(unittest.TestCase):
    def test_blockquote_continuation_marker_is_idempotent(self) -> None:
        source = (
            '<div dir="rtl" align="right">\n\n'
            '> «یک نقل‌قول فارسی»\n'
            '>\n'
            '> — نام نویسنده\n\n'
            '</div>\n'
        )
        result = render(source)
        self.assertEqual(render(result), result)
        self.assertIn('\n>\n', result)
        self.assertNotIn('<div dir="ltr" align="left">\n\n>\n', result)


    def test_link_destination_stays_plain(self):
        url = 'https://protobuf.dev/programming-guides/encoding/'
        result = render(f'برای مطالعه [راهنمای Protocol Buffers]({url}) را ببینید.')
        self.assertIn(f']({url})', result)
        self.assertEqual(render(result), result)

    def test_english_headings_and_list_items_remain_markdown(self) -> None:
        source = (
            '<div dir="rtl" align="right">\n\n'
            '## Snapshot Isolation\n\n'
            '- **Atomicity**\n'
            '- **Consistency**\n\n'
            '</div>\n'
        )
        result = render(source)
        self.assertEqual(render(result), result)
        self.assertIn('## <span dir="ltr">Snapshot Isolation</span>', result)
        self.assertIn('- **<span dir="ltr">Atomicity</span>**', result)
        self.assertNotIn('<div dir="ltr" align="left">\n\n- ', result)

if __name__ == "__main__":
    unittest.main()
