"""Canonical, reversible direction markup for the translation's Markdown subset."""
import re
from pathlib import Path
import sys

FA = re.compile(r'[آ-ی]')
CONTROL = re.compile(r'[\u200e\u200f\u2066-\u2069\u202a-\u202e]')
WORD = r'\$?[A-Za-z0-9À-ÿ]+(?:[+./:@’_-][A-Za-z0-9À-ÿ]+)*'
LATIN = re.compile(
    r'Dr\. Dobb’s Journal|O\((?:log )?n\)|B\+(?!\w)|tail -n [0-9]+|'
    r'https?://[^\s|()]+[\w/]|' + WORD + r'(?: ' + WORD + r')*'
)
PROTECTED_INLINE = re.compile(r'(?<=\]\()https?://[^)\s]+|\\\(.*?\\\)|\$[^$]+\$|\x60+[^\x60]+\x60+')
OPEN = '<div dir="rtl" align="right">'
LEFT = '<div dir="ltr" align="left">'
SPAN = '<span dir="ltr">'

def plain(line):
    if line in (OPEN, LEFT, '</div>'):
        return ''
    return CONTROL.sub('', line.replace(SPAN, '').replace('</span>', ''))

def runs(text):
    """Keep surrounding punctuation in the paragraph's direction."""
    i = 0
    for m in LATIN.finditer(text):
        if m.start() > i:
            yield text[i:m.start()], False
        yield m.group(), True
        i = m.end()
    if i < len(text):
        yield text[i:], False

def wrap_latin(text):
    return ''.join(SPAN + part + '</span>' if latin and part else part
                   for part, latin in runs(text))

def inline(s):
    """Wrap Latin text, but never inject HTML into LaTeX or inline code."""
    out = []
    i = 0
    for m in PROTECTED_INLINE.finditer(s):
        out.append(wrap_latin(s[i:m.start()]))
        token = m.group()
        if token.startswith(chr(96)):
            out.append(SPAN + token + '</span>')
        else:
            out.append(token)
        i = m.end()
    out.append(wrap_latin(s[i:]))
    return ''.join(out)

def render(src):
    if "<!-- reader-nav -->" in src:
        body, nav = src.split("<!-- reader-nav -->", 1)
        return render(body).removesuffix("</div>\n") + "<!-- reader-nav -->" + nav
    out = [OPEN, '']
    code = False
    math_block = False
    for raw in src.splitlines():
        if raw in (OPEN, LEFT, '</div>'):
            continue
        line = plain(raw)
        if not line:
            if out[-1]:
                out.append('')
            continue
        if line.startswith(chr(96) * 3):
            code = not code
            out.append(line)
        elif code:
            out.append(line)
        elif math_block:
            out.append(line)
            if r'\]' in line:
                math_block = False
        elif line.lstrip().startswith(r'\['):
            out.append(line)
            if r'\]' not in line:
                math_block = True
        elif line.startswith(('<!--', '![', '|---')):
            out.append(line)
        elif line.startswith('>'):
            out.append(line if line.strip() == '>' else inline(line))
        elif re.match(r'^\s*(?:[-*+]|[0-9]+[.)])\s+', line):
            marker = re.match(r'^\s*(?:[-*+]|[0-9]+[.)])\s+', line).group()
            out.append(marker + inline(line[len(marker):]))
        elif line.startswith('#'):
            out.append(inline(line))
        elif line.startswith('|'):
            out.append('|'.join(inline(cell) for cell in line.split('|')))
        elif not FA.search(line):
            out.extend([LEFT, '', line, '', '</div>', ''])
        else:
            out.append(inline(line))
    return '\n'.join(out).rstrip() + '\n\n</div>\n'

if __name__ == '__main__':
    for page in Path('fa').rglob('*.md'):
        if page.name == "README.md":
            continue
        current = page.read_text()
        result = render(current)
        assert render(result) == result, page
        if '--check' in sys.argv:
            assert current == result, page
        elif result != current:
            page.write_text(result)
