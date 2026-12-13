from pathlib import Path
import re
def isolate(s):
    if not re.search('[آ-ی]',s): return s
    return '\u200f'+re.sub(r'[A-Za-z][A-Za-z0-9./-]*(?: [A-Za-z][A-Za-z0-9./-]*)*',lambda m:'\u2066'+m[0]+'\u2069\u200f',s)
for p in Path('fa').rglob('*.md'):
    out=[]
    for line in p.read_text().splitlines():
        if line.startswith(('![','<!--','    ')) or '\u200f' in line:out.append(line)
        elif line.startswith('|'):out.append('|'.join(map(isolate,line.split('|'))))
        else:
            prefix=re.match(r'^(?:#+ |[- >] )?',line)[0]
            out.append(prefix+isolate(line[len(prefix):]))
    p.write_text('\n'.join(out)+'\n')
