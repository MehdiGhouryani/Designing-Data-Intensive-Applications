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

schema, = re.findall(r'```sql\n(.*?)\n```', Path('fa/03/08.md').read_text(), re.S)
cypher = re.findall(r'```cypher\n(.*?)\n```', Path('fa/03/09.md').read_text(), re.S)
assert len(cypher) == 4
if len(sys.argv) == 2:
    pages = subprocess.check_output(['pdftotext','-layout','-f','111','-l','113',sys.argv[1],'-'],text=True)
    for snippet in [schema, *cypher]:
        assert ' '.join(snippet.split()) in ' '.join(pages.split()), snippet
db.executescript(schema)
db.execute("INSERT INTO vertices VALUES (1,'Person','{}'),(2,'Location','{}')")
db.execute("INSERT INTO edges VALUES (1,1,2,'BORN_IN','{}')")
assert db.execute("SELECT head_vertex FROM edges WHERE tail_vertex=1").fetchone() == (2,)
assert db.execute("SELECT tail_vertex FROM edges WHERE head_vertex=2").fetchone() == (1,)
