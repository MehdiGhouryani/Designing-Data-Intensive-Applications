"""Check the cumulative local editions after both build commands."""
from pathlib import Path
from docx import Document
from subprocess import check_output
import re
import unittest


class Editions(unittest.TestCase):
    def test_chapters_three_and_four(self):
        pages = sorted(Path('fa').glob('0[34]/*.md'))
        figures = [alt for page in pages for alt in
                   re.findall(r'!\[([^\]]+)\]\(', page.read_text())]
        for suffix in ('', '-mobile'):
            with self.subTest(suffix=suffix):
                stem = Path('dist', 'DDIA-fa' + suffix)
                doc = Document(stem.with_suffix('.docx'))
                descriptions = [s._inline.docPr.get('descr') for s in doc.inline_shapes]
                for alt in figures:
                    self.assertIn(alt, descriptions)
                pdf = check_output(['pdftotext', str(stem.with_suffix('.pdf')), '-']).decode()
                for name in ('ChatApp', 'EventStoreDB', 'TileDB', 'Exploratorium', 'handiwork', 'SlateDB', 'handheld', 'fsync', 'NVMe', 'vacuum', 'gkm929', 'InnoDB', 'Postgres', 'Memcached', 'VoltDB', 'SingleStore', 'TimesTen', 'RAMCloud', 'Redis', 'Couchbase', 'Priority Queue'):
                    self.assertIn(name, pdf)
                    self.assertTrue(any(name in p.text for p in doc.paragraphs))


if __name__ == '__main__':
    unittest.main()
