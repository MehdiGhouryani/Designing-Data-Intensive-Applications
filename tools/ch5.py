"""Chapter five reading diagrams."""
from cloud import start, box, label as t, arrow, white, ink, sea, mint, orange, sand
import cloud as c


def save(name):
    c.im.save(f"figures/{name}.png", optimize=True)


def card(x, y, w, h, title, color=ink, size=36):
    box(x, y, w, h, white, 22)
    box(x + 12, y + 12, w - 24, 78, color, 16)
    t(x + w // 2, y + 50, title, size, white)

start(675)
for x, title, pairs in [
    (15,'کلاینت قدیمی و سرویس جدید',['گذشته','آینده']),
    (810,'کلاینت جدید و سرویس قدیمی',['آینده','گذشته'])]:
    card(x,15,775,645,title)
    for y,kind,direction in zip([162,414],['درخواست','پاسخ'],pairs):
        back=direction=='گذشته'
        t(x+387,y,kind,38)
        t(x+173,y+69,'کد قدیمی' if back else 'کد جدید',32)
        arrow(x+277,x+498,y+69,sea if back else orange)
        t(x+603,y+69,'کد جدید' if back else 'کد قدیمی',32)
        box(x+45,y+123,685,82,mint if back else sand)
        t(x+387,y+164,'سازگاری با '+direction,35,sea if back else orange)
save('05-00-api')

import json
encoded=json.dumps(42).encode('utf8')
assert encoded.hex()=='3432' and json.loads(encoded)==42
start(482)
for y,name,left,right,col in [(14,'Encoding','42','0x34  0x32',sea),(249,'Decoding','0x34  0x32','42',orange)]:
    card(15,y,1570,219,name,col)
    for x,item in [(370,left),(1230,right)]:
        t(x,y+146,item,41,col)
        t(x,y+193,'عدد در حافظه' if item=='42' else 'بایت‌های متن جیسون',27)
    arrow(616,984,y+156,col)
save('05-01')

start(550)
for i,(head,body) in enumerate([('وابستگی به زبان','زبان دیگری داده را می‌خواند؟'),('امنیت','ورودی قابل اعتماد است؟'),('نسخه‌بندی','نسخه‌ها با هم سازگارند؟'),('کارایی','زمان پردازش و حجم خروجی چقدر است؟')]):
    x,y=15+795*(i%2),15+268*(i//2)
    card(x,y,775,238,head,sea if i in (0,3) else ink)
    t(x+387,y+160,body,32)
save('05-02')
