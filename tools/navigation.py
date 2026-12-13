"""Generate the reader index and cross-section links without touching book text."""
import os
import re
import sys
from pathlib import Path
from rtl import plain

index = Path('fa/README.md')
pages = [Path('fa/preface.md'), *sorted(Path('fa').glob('[0-9][0-9]/*.md')), Path('fa/terms.md')]
marker = '<!-- reader-nav -->'

def write(path, body):
    if '--check' in sys.argv:
        assert path.read_text() == body, f'Run python3 tools/navigation.py for {path}'
    else:
        path.write_text(body)

toc = ['<div dir="rtl" align="right">', '', '# فهرست کتاب', '', '[دانلود نسخه‌ها](../README.md) · [پیشگفتار](preface.md) · [واژه‌نامه](terms.md)', '']
for i, page in enumerate(pages):
    source = page.read_text()
    body = source.split(marker)[0].rstrip() if marker in source else source.rstrip().removesuffix('</div>').rstrip()
    if page.parent != index.parent:
        title = plain(re.search(r'^#{1,2} (.+)$', body, re.M)[1]).replace('**','')
        if page.stem == '00':
            toc.extend(['','## '+('فصل اول' if page.parent.name=='01' else title.split(' • ')[0]),''])
            title = title.split(' • ')[-1]
        toc.append(f'- [{title}]({page.relative_to(index.parent)})')
    links = []
    for text, target in [('بخش قبل', pages[i-1] if i else None), ('فهرست کتاب', index), ('بخش بعد', pages[i+1] if i+1<len(pages) else None)]:
        if target:
            links.append(f'[{text}]({os.path.relpath(target, page.parent)})')
    write(page,body+'\n\n'+marker+'\n\n---\n\n'+' · '.join(links)+'\n\n</div>\n')
write(index,'\n'.join(toc)+'\n\n</div>\n')
for file in [*pages,index,Path('README.md')]:
    for raw_link in re.findall(r'\]\(([^)]+)\)',file.read_text()):
        link = plain(raw_link)
        if link.startswith(('http://', 'https://')) and not link.startswith('https://github.com/'):
            continue
        dest = Path(link.split('/refs/heads/main/')[-1]) if link.startswith('https://github.com/') else file.parent/link
        assert dest.is_file(), (file,link)
