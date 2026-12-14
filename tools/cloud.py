"""Technical figures for chapter 1. Requires Pillow with RAQM and fontconfig."""
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
import subprocess

ink, sea, orange, paper = '#112E49','#006C68','#AC471B','#F3F7F9'
mint, sand, white = '#BDE9E0','#FCE1C0','#FFFFFF'
@lru_cache(None)
def font(size, bold, latin):
    family = ('DejaVu Sans' if latin else 'Noto Sans Arabic') + (':bold' if bold else '')
    path = subprocess.check_output(['fc-match','-f','%{file}',family],text=True)
    return ImageFont.truetype(path,size)
def label(x,y,t,z=32,c=ink,b=True):
    latin=t.isascii()
    f=font(z,b,latin or any(ch.isascii() and ch.isalnum() for ch in t))
    opt=dict(font=f,direction='ltr' if latin else 'rtl')
    l,a,r,h=D.textbbox((0,0),t,**opt)
    assert x-(r-l)/2>=0 and x+(r-l)/2<=1600,t
    D.text((x-(r+l)/2,y-(a+h)/2),t,c,**opt)
def box(x,y,w,h,c,r=24):
    D.rounded_rectangle((x,y,x+w,y+h),radius=r,fill=c)
def start(h):
    global im,D
    im=Image.new('RGB',(1600,h),paper)
    D=ImageDraw.Draw(im)
def finish(n):
    im.save(f'figures/01-{n:02d}.png',optimize=True)
def arrow(x,end,y,c=sea):
    D.line((x,y,end-12,y),c,7)
    D.polygon([(end-22,y-16),(end,y),(end-22,y+16)],c)
def disk(x,y,c):
    D.rectangle((x-69,y-39,x+69,y+37),c)
    for i in (37,10,-17,-42):
        D.ellipse((x-69,y+i-18,x+69,y+i+18),c,outline=white,width=4)
def cpu(x,y,c):
    for k in range(-40,41,20):
        D.line((x+k,y-64,x+k,y+64),c,6)
        D.line((x-64,y+k,x+64,y+k),c,6)
    box(x-51,y-51,102,102,c,10)
    box(x-34,y-34,68,68,white,6)
    box(x-23,y-23,46,46,c,4)

start(590)
for x,c,title,who,example in [(280,ink,'نرم‌افزار داخلی','بهره‌برداری داخلی','کد خود برنامه'),(800,sea,'نرم‌افزار آماده','بهره‌برداری داخلی','میزبانی پایگاه داده روی IaaS'),(1320,orange,'نرم‌افزار آماده','بهره‌برداری بیرونی','خدمت ابری یا SaaS')]:
    box(x-240,30,480,327,white)
    box(x-240,30,480,94,c)
    label(x,76,title,38,white)
    label(x,182,who,36,c)
    D.line((x-185,235,x+185,235),'#CCDDE3',3)
    if x==280:
        label(x,293,example,30,ink,False)
    else:
        phrase, abbr=example.rsplit(' ',1)
        label(x+48,293,phrase,29,ink,False)
        label(x-(155 if x==800 else 102),293,abbr,29,ink,False)
arrow(52,1550,422,ink)
for x in range(82,1520):
    color=ink if x<540 else sea if x<1060 else orange
    D.line((x,418,x,426),color)
for x,col in [(280,ink),(800,sea),(1320,orange)]:
    D.line((x,357,x,422),col,4)
    D.ellipse((x-21,401,x+21,443),white,outline=col,width=4)
D.polygon([(78,406),(50,422),(78,438)],ink)
for x,c,t in [(280,ink,'بیشتر'),(1320,orange,'کمتر')]:
    D.ellipse((x-11,411,x+11,433),c)
    label(x,483,'کنترل '+t,32,c)
    label(x,543,'سرمایه‌گذاری '+t,32,c)
D.ellipse((789,411,811,433),sea)
finish(5)

start(660)
label(800,60,'تقاضای یکسان، دو شیوهٔ تأمین ظرفیت',42)
loads=[1,1,2,6,6,5,2,1,1,1,2,4,5,3,1,1]
for i,title in enumerate(['ظرفیت ثابت برای اوج بار','ظرفیت متناسب با تقاضا']):
    x=40+i*780
    box(x,120,740,425,white)
    label(x+370,180,title,36,ink)
    for j,v in enumerate(loads):
        left=x+55+j*40
        cap=6 if not i else min(6,v+int(j in [2,5,6,10,13,14]))
        box(left,465-cap*35,34,cap*35,sand,4)
        for dy in range(v*35+6,cap*35-7,14):D.line((left+6,465-dy,left+28,459-dy),orange,2)
        box(left,465-v*35,34,v*35,sea,4)
    arrow(x+48,x+695,480,ink)
    label(x+365,516,'زمان',26)
for x,c,t in [(535,sea,'ظرفیت مصرف‌شده'),(1040,sand,'ظرفیت بلااستفاده')]:
    box(x+167,582,40,40,c,7)
    if c==sand:
        for yy in [597,610]:D.line((x+174,yy,x+200,yy-7),orange,2)
    label(x-24,600,t,33)
finish(6)

start(612)
for y,title,source,route,c in [(28,'رایانهٔ سنتی','دیسک محلی','درون یک ماشین',sea),(316,'نمونهٔ ابری','S3','انتقال از شبکه',orange)]:
    box(30,y,1540,266,white)
    box(1210,y+18,340,230,c)
    label(1380,y+92,title,35,white)
    label(1380,y+163,'مسیر خواندن',28,white,False)
    if y==28:disk(205,y+100,c)
    else:
        for dx,dy,r in [(-48,8,35),(0,-10,51),(47,9,34)]:D.ellipse((205+dx-r,y+100+dy-r,205+dx+r,y+100+dy+r),c)
        box(157,y+100,96,43,c,2)
    label(205,y+209,source,32)
    cpu(993,y+100,c)
    label(993,y+209,'پردازنده و حافظه',32)
    if c==sea:
        arrow(336,858,y+113,c)
    else:
        for x in range(336,800,42):
            D.line((x,y+113,x+22,y+113),c,7)
        arrow(798,858,y+113,c)
    label(600,y+62,route,32,c)
    label(600,y+176,'خواندن داده',28,ink,False)
finish(7)

start(698)
for x,c,title,items in [(36,ink,'میزبانی شخصی',['پایش فضای آزاد دیسک','افزودن دیسک پیش از پر شدن','آماده‌سازی و نگهداری ماشین‌ها']),(820,sea,'خدمات ابری',['پایش مصرف و هزینه','بررسی سهمیهٔ منابع','انتخاب و یکپارچه‌سازی سرویس‌ها'])]:
    box(x,30,744,432,white)
    box(x,30,744,100,c)
    label(x+372,80,title,40,white)
    for j,t in enumerate(items):
        y=194+98*j
        D.ellipse((x+650,y-21,x+692,y+21),c)
        D.line([(x+660,y),(x+669,y+8),(x+683,y-9)],white,5)
        label(x+326,y,t,32,ink,False)
    D.line((x+372,462,x+372,521),c,7)
box(36,514,1528,150,mint)
label(800,561,'هدف مشترک در هر دو شیوه',34,sea)
label(800,623,'پایش سرویس، تشخیص علت اختلال و حفظ قابلیت اطمینان',34)
finish(8)
