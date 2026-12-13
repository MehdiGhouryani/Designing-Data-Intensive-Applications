"""Check the chapter 3 examples against an optional local original."""
import re
import subprocess
import sys
from pathlib import Path
import sqlite3

text = Path('fa/03/06.md').read_text()
blocks = re.findall(r'```\w+\n(.*?)\n```', text, re.S)
assert len(blocks) == 4
if len(sys.argv) == 2:
    source = subprocess.check_output(['pdftotext','-layout','-f','105','-l','107',sys.argv[1],'-'],text=True)
    for block in blocks:
        assert ' '.join(block.split()) in ' '.join(source.split()), block
db = sqlite3.connect(':memory:')
db.create_function('date_trunc',2,lambda unit,date: date[:7] if unit=='month' else None)
db.execute('CREATE TABLE observations(observation_timestamp, family, num_animals)')
db.executemany('INSERT INTO observations VALUES (?,?,?)', [
    ('2026-01-03','Sharks',2), ('2026-01-10','Dolphins',4),
    ('2026-01-21','Sharks',3), ('2026-02-02','Sharks',1)])
assert dict(db.execute(blocks[2])) == {'2026-01':5, '2026-02':1}
