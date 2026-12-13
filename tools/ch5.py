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


# Unknown fields can be lost when old code reads and rewrites a newer record.
start(700)
card(16,15,1568,670,'از دست رفتن فیلد ناشناخته در کد قدیمی',sea,36)
panels=[
    (40,'رکورد ذخیره‌شده',sea,['userName = Martin','favoriteNumber = 1337','photoURL = ...','interests = [...]']),
    (430,'مدل کد قدیمی',ink,['userName','favoriteNumber','interests','photoURL ناشناخته است']),
    (820,'به‌روزرسانی',orange,['favoriteNumber = 42','photoURL در شیء نیست','فیلد ناشناخته حفظ نمی‌شود']),
    (1210,'ذخیرهٔ دوباره',orange,['userName = Martin','favoriteNumber = 42','interests = [...]','photoURL حذف شده است'])
]
for x,title,color,lines in panels:
    box(x,145,350,425,white,18)
    box(x+10,155,330,70,color,14)
    t(x+175,190,title,28,white)
    for i,line in enumerate(lines):
        t(x+175,285+i*65,line,22,orange if 'ناشناخته' in line or 'حذف' in line else ink,False)
for x in (392,782,1172):
    arrow(x,x+34,360,sea)
t(800,625,'اگر کد قدیمی فیلدهای ناشناخته را نگه ندارد، نوشتن دوباره می‌تواند داده را حذف کند.',25,ink,False)
save('05-00')

# Open/closed JSON Schema models and a compact MessagePack example.
start(760)
card(16,15,1568,730,'از طرح‌واره تا بایت: دو تصمیم در کدگذاری داده',sea,36)
for x,title,flag,desc,color in [
    (40,'مدل محتوای باز','additionalProperties = true','فیلد تعریف‌نشده پذیرفته می‌شود',mint),
    (830,'مدل محتوای بسته','additionalProperties = false','فیلد تعریف‌نشده رد می‌شود',sand)
]:
    box(x,135,730,205,white,18)
    box(x+12,147,706,66,color,14)
    t(x+365,180,title,30,ink)
    t(x+365,248,flag,27,sea if color==mint else orange,False)
    t(x+365,300,desc,27,ink,False)
box(40,365,1520,310,white,18)
box(52,377,700,65,sea,14)
box(848,377,700,65,orange,14)
t(402,410,'رکورد متنی JSON',30,white)
t(1198,410,'نمایش باینری MessagePack',30,white)
for i,line in enumerate(['userName: Martin','favoriteNumber: 1337','interests: [...]']):
    t(400,492+i*48,line,25,ink,False)
parts=[('0x83',75),('0xa8',75),('userName',145),('0xa6',75),('Martin',125)]
x=875
for label_text,width in parts:
    box(x,480,width,65,mint,10)
    t(x+width//2,512,label_text,22,ink,False)
    x+=width+8
t(1198,588,'۶۶ بایت',29,orange)
t(402,588,'۸۱ بایت بدون فاصله',27,sea)
t(800,715,'کاهش حجم در این نمونه اندک است؛ قالب باینری خوانایی متن را هم از بین می‌برد.',24,ink,False)
save('05-03')


# Protocol Buffers: field tags replace field names and support schema evolution.
start(760)
card(16,15,1568,730,'Protocol Buffers: شمارهٔ فیلد به‌جای نام فیلد',sea,36)
box(40,135,700,320,white,18)
box(52,147,676,65,sea,14)
t(390,180,'طرح‌وارهٔ Person',31,white)
schema_rows=[
    ('۱','string','user_name'),
    ('۲','int64','favorite_number'),
    ('۳','repeated string','interests')
]
for i,(number,kind,name) in enumerate(schema_rows):
    y=260+i*62
    box(75,y-25,65,48,mint,9); t(107,y,number,24,ink)
    t(320,y,kind,24,sea,False)
    t(565,y,name,24,ink,False)
box(800,135,760,320,white,18)
box(812,147,736,65,orange,14)
t(1180,180,'رکورد کدگذاری‌شده',31,white)
fields=[
    ('برچسب ۱','Martin',mint),
    ('برچسب ۲','0xB9  0x0A',sand),
    ('برچسب ۳','daydreaming',mint),
    ('برچسب ۳','hacking',mint)
]
for i,(tag,value,color) in enumerate(fields):
    y=250+i*48
    box(855,y-20,160,40,color,8)
    t(935,y,tag,21,ink)
    t(1265,y,value,23,ink,False)
box(40,485,1520,190,white,18)
box(52,497,1496,58,mint,14)
t(800,526,'تکامل طرح‌واره',29,sea)
t(800,592,'فیلد تازه با برچسب تازه؛ کد قدیمی فیلد ناشناخته را رد می‌کند و حفظ می‌کند.',25,ink,False)
t(800,635,'شمارهٔ برچسب حذف‌شده را دوباره به کار نبرید؛ تغییر نوع داده ممکن است مقدار را ببُرد.',23,orange,False)
t(800,715,'نام فیلد در دادهٔ باینری نیست؛ شمارهٔ برچسب و نوع داده برای خواندن کافی‌اند.',23,sea,False)
save('05-04')
