"""Render the Persian Markdown subset to DOCX, then export PDF with LibreOffice."""
from pathlib import Path
import subprocess, shutil, sys
from rtl import plain, runs, FA
mobile = "--mobile" in sys.argv
from docx import Document
def manuscript():
    files = ['fa/preface.md', *sorted(Path('fa').glob('[0-9][0-9]/*.md')), 'fa/terms.md']
    for path in files:
        code=False
        for line in Path(path).read_text().splitlines():
            if line == "<!-- reader-nav -->": break
            if line.startswith('```'):
                code=not code
                continue
            if code:
                yield '%'+line
                continue
            line=plain(line)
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
if mobile:
 s.page_width=Cm(12.6);s.page_height=Cm(23)
 s.left_margin=s.right_margin=Cm(.75)
 s.top_margin=s.bottom_margin=Cm(1.35)
 s.header_distance=s.footer_distance=Cm(.52)
def tag(e,n,**kw):
 a=E('w:'+n);e.append(a)
 for k,v in kw.items():a.set(qn('w:'+k),str(v))
 return a
def put(p,t,z=11.5,c='203550',b=False,l=False):
 pp=p._p.get_or_add_pPr()
 rtl=not l and bool(FA.search(t))
 if rtl:tag(pp,'bidi')
 p.alignment=0
 f=p.paragraph_format;f.line_spacing=Pt(z*1.43);f.space_after=Pt(2)
 for x,en in runs(t):
  if not x:continue
  r=p.add_run(x);r.font.name='DejaVu Sans Mono' if l else 'DejaVu Sans';r.font.size=Pt(z if l else z*.8);r.font.color.rgb=RGBColor.from_string(c);r.bold=b
  pr=r._r.get_or_add_rPr();pr.rFonts.set(qn('w:cs'),'Noto Naskh Arabic');tag(pr,'szCs',val=int(z*2))
  if b:tag(pr,'bCs')
  if not en:tag(pr,'rtl')
  else:tag(pr,'rtl',val='0')
put(s.header.paragraphs[0],'طراحی برنامه‌های داده‌محور   /   ویرایش دوم',10,'087972',True)
p=s.footer.paragraphs[0];put(p,'برگردان فارسی   /   ',10,'087972');tag(p._p,'fldSimple',instr='PAGE')
chapter_two=False
table=None
for line in manuscript():
 if line.startswith('@فصل ۲ '): chapter_two=True
 a=line[0];t=line[1:].strip()
 if a=='|' and mobile:
  cells=t.split('|')
  if table is None:
   table=cells
  else:
   for i,(name,value) in enumerate(zip(table,cells)):
    q=d.add_paragraph()
    if i==0:tag(q._p.get_or_add_pPr(),'shd',fill='DAEEEB')
    put(q,value if i==0 else name+'  •  '+value,11,'104D53',i==0)
    q.paragraph_format.keep_with_next=i<len(cells)-1
  continue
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
 if a=='%':
  tag(p._p.get_or_add_pPr(),'shd',fill='E9F3F7')
  put(p,line[1:],8.9 if mobile else 10,'0D4960',False,True)
  p.paragraph_format.space_after=Pt(0)
  p.paragraph_format.keep_with_next=True
  continue
 if a=='^':
  r=p.add_run(t);r.font.name='DejaVu Sans';r.font.size=Pt(9.5)
  p.paragraph_format.keep_together=True
  p.paragraph_format.space_after=Pt(8)
  continue
 if a=='~':
  file, alt=t.split('|')
  p.alignment=1
  shape=p.add_run().add_picture(file,width=Cm(11 if mobile else 15 if file.endswith("02-01.png") else 16.7))
  shape._inline.docPr.set('descr',alt)
  p.paragraph_format.keep_with_next=False
  continue
 if a in '#+!@':p.paragraph_format.keep_with_next=True
 if (a=='@' and (not mobile or t.startswith(('فصل ۹    /    صفحهٔ ۳۴۵','فصل ۸    /    صفحه‌های ۳۳۷','فصل ۵    /    صفحه‌های ۱۹۳','فصل ۶    /    صفحه‌های ۲۴۴','فصل ۷    /    صفحه‌های ۲۷۳','فصل ۸    /    صفحه‌های ۳۲۳','فصل ۵    /    صفحه‌های ۱۶۱','فصل ۴    /    صفحه‌های ۱۵۱','فصل ۴    /    صفحه‌های ۱۱۵','فصل ۳    /    صفحه‌های ۱۰۸','فصل ۲    /    صفحه‌های ۳۳','فصل ۳    /    صفحه‌های ۶۵','فصل ۱    /    صفحه‌های ۱ و ۲','پیوست','فصل ۱    /    صفحه‌های ۲۶','فصل ۲    /    صفحه‌های ۵۷')))):p.paragraph_format.page_break_before=True
 if a=='+' and not t.startswith(('توماس','مارتین')):p.style='Heading 2';p.paragraph_format.space_before=Pt(4)
 if t=='محاسبهٔ صدک‌ها' and mobile:p.paragraph_format.page_break_before=True
 if t=='جمع‌بندی' and a=='#' and chapter_two and not mobile:p.paragraph_format.page_break_before=True
 if a=='#':p.style='Heading 1';p.paragraph_format.space_before=Pt(5)
 if a=='!':tag(p._p.get_or_add_pPr(),'shd',fill='E5F3F2' if 'مترجم' in t else 'FCF1D8')
 if a=='>':put(p,t,9,'085E73',False,True);continue
 if a in '#+!@':put(p,t,{'#':18,'+':13,'!':11,'@':10}[a],'143451' if a=='#' else ('845119' if a=='!' and 'مترجم' not in t else '087972'),True)
 else:put(p,line.strip())
stem='DDIA-fa-mobile' if mobile else 'DDIA-fa'
doc=Path('dist')/(stem+'.docx')
d.save(doc)
doc.with_suffix('.pdf').unlink(missing_ok=True)
subprocess.run([shutil.which('soffice') or 'libreoffice','--headless','--convert-to','pdf','--outdir','dist',str(doc)],check=True)
assert doc.with_suffix('.pdf').stat().st_size>0
