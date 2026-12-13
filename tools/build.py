"""Render the Persian Markdown subset to DOCX, then export PDF with LibreOffice."""
from pathlib import Path
import subprocess, shutil
from docx import Document
def manuscript():
    files = ['fa/preface.md', *sorted(Path('fa').glob('[0-9][0-9]/*.md')), 'fa/terms.md']
    for path in files:
        for line in Path(path).read_text().splitlines():
            line=re.sub(r'[\u200f\u2066\u2069]', '',line)
            if not line.strip() or line.startswith('|---'):
                continue
            if Path(path).name=='references.md' and line.startswith('['):
                yield '^'+line
                continue
            if line.startswith('!['):
                alt, img = line[2:-1].split('](')
                yield '~'+str(Path(path).parent/img)+'|'+alt
                continue
            line=line.replace('**','')
            if line.startswith('<!-- page '):
                yield '@'+line[10:-4]
            elif line.startswith('|'):
                yield line.rstrip('|')
            else:
                for prefix, marker in [('    ','>'),('## ','+'),('# ','#'),('> ','!'),('- ','• ')]:
                    if line.startswith(prefix):
                        line=marker+line[len(prefix):]
                        break
                yield line+'\n'
Path('dist').mkdir(exist_ok=True)
from docx.shared import Pt,Cm,RGBColor
from docx.oxml import OxmlElement as E
from docx.oxml.ns import qn
import re
d=Document();s=d.sections[0];s.page_width=Cm(21);s.page_height=Cm(29.7);s.left_margin=s.right_margin=Cm(1.95);s.top_margin=s.bottom_margin=Cm(1.95)
def tag(e,n,**kw):
 a=E('w:'+n);e.append(a)
 for k,v in kw.items():a.set(qn('w:'+k),str(v))
 return a
def put(p,t,z=11.5,c='203550',b=False,l=False):
 pp=p._p.get_or_add_pPr()
 if not l:tag(pp,'bidi')
 p.alignment=0
 f=p.paragraph_format;f.line_spacing=Pt(z*1.43);f.space_after=Pt(2)
 for x in re.split(r'([a-zA-Z0-9][a-zA-Z0-9./:@’_-]*(?: [a-zA-Z0-9./@_-]+)*)',t) if not l else [t]:
  if not x:continue
  en=l or re.match('[A-Za-z0-9]',x)
  r=p.add_run(x);r.font.name='DejaVu Sans Mono' if l else 'DejaVu Sans';r.font.size=Pt(z if l else z*.8);r.font.color.rgb=RGBColor.from_string(c);r.bold=b
  pr=r._r.get_or_add_rPr();pr.rFonts.set(qn('w:cs'),'Noto Naskh Arabic');tag(pr,'szCs',val=int(z*2))
  if b:tag(pr,'bCs')
  if not en:tag(pr,'rtl')
  else:tag(pr,'rtl',val='0')
put(s.header.paragraphs[0],'طراحی برنامه‌های داده‌محور      /      ویرایش دوم                                        دفتر  ۰۱',10,'087972',True)
p=s.footer.paragraphs[0];put(p,'برگردان فارسی      •      پیشگفتار و فصل اول                  /      ',10,'087972');tag(p._p,'fldSimple',instr='PAGE')
table=None
for line in manuscript():
 a=line[0];t=line[1:].strip()
 if a=='|':
  cells=t.split('|')
  if table is None:
   table=d.add_table(rows=0,cols=len(cells));tag(table._tbl.tblPr,'bidiVisual')
  head=not len(table.rows)
  for cell,x in zip(table.add_row().cells,cells):
   tag(cell._tc.get_or_add_tcPr(),'shd',fill='116D71' if head else ('E4F2F1' if len(table.rows)%2==0 else 'F2F6FA'))
   put(cell.paragraphs[0],x,10.5,'FFFFFF' if head else '173750',head)
  continue
 table=None;p=d.add_paragraph()
 if a=='^':
  r=p.add_run(t);r.font.name='DejaVu Sans';r.font.size=Pt(9.5)
  p.paragraph_format.keep_together=True
  p.paragraph_format.space_after=Pt(8)
  continue
 if a=='~':
  file, alt=t.split('|')
  shape=p.add_run().add_picture(file,width=Cm(12 if file.endswith('01-03.png') else 15.7))
  shape._inline.docPr.set('descr',alt)
  p.paragraph_format.keep_with_next=True
  continue
 if a in '#+!@':p.paragraph_format.keep_with_next=True
 if a=='@' or t=='قراردادهای نگارشی کتاب':p.paragraph_format.page_break_before=True
 if a=='#':p.style='Heading 1';p.paragraph_format.space_before=Pt(5)
 if a=='!':tag(p._p.get_or_add_pPr(),'shd',fill='FCF1D8')
 if a=='>':put(p,t,9,'085E73',False,True);continue
 if a in '#+!@':put(p,t,{'#':18,'+':13,'!':11,'@':10}[a],'143451' if a=='#' else ('845119' if a=='!' else '087972'),True)
 else:put(p,line.strip())
d.save('dist/DDIA-fa.docx')
subprocess.run([shutil.which('soffice') or 'libreoffice','--headless','--convert-to','pdf','--outdir','dist','dist/DDIA-fa.docx'],check=True)
assert Path('dist/DDIA-fa.pdf').stat().st_size>0
