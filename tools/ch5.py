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
    (430,'مدل کد قدیمی',ink,['userName','favoriteNumber','interests','نشانی عکس ناشناخته است']),
    (820,'به‌روزرسانی',orange,['favoriteNumber = 42','نشانی عکس در شیء نیست','فیلد ناشناخته حفظ نمی‌شود']),
    (1210,'ذخیرهٔ دوباره',orange,['userName = Martin','favoriteNumber = 42','interests = [...]','نشانی عکس حذف شده است'])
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
t(402,410,'JSON',30,white)
t(1198,410,'MessagePack',30,white)
for i,line in enumerate(['userName: Martin','favoriteNumber: 1337','interests: [...]']):
    t(400,492+i*48,line,25,ink,False)
parts=[('0x83',75),('0xa8',75),('userName',145),('0xa6',75),('Martin',125)]
x=875
for label_text,width in parts:
    box(x,480,width,65,mint,10)
    t(x+width//2,512,label_text,22,ink,False)
    x+=width+8
t(1198,588,'۶۶ بایت',29,orange)
t(402,641,'۸۱ بایت بدون فاصله',27,sea)
t(800,715,'کاهش حجم در این نمونه اندک است؛ قالب باینری خوانایی متن را هم از بین می‌برد.',24,ink,False)
save('05-03')


# Protocol Buffers: field tags replace field names and support schema evolution.
start(760)
card(16,15,1568,730,'پروتکل بافرز، شمارهٔ فیلد به‌جای نام فیلد',sea,36)
box(40,135,700,320,white,18)
box(52,147,676,65,sea,14)
t(390,180,'Person',31,white)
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
t(800,592,'برای فیلد تازه برچسب تازه بگذارید. کد قدیمی می‌تواند از فیلد ناشناخته بگذرد و آن را حفظ کند.',25,ink,False)
t(800,635,'شمارهٔ برچسب حذف‌شده را دوباره به کار نبرید؛ تغییر نوع داده ممکن است مقدار را ببُرد.',23,orange,False)
t(800,715,'نام فیلد در دادهٔ باینری نیست؛ شمارهٔ برچسب و نوع داده برای خواندن کافی‌اند.',23,sea,False)
save('05-04')


# Avro writer/reader schema resolution and schema storage strategies.
start(820)
card(16,15,1568,790,'آورو، تطبیق طرح‌وارهٔ نویسنده و خواننده',sea,38)
box(45,135,650,345,white,18)
box(905,135,650,345,white,18)
box(57,147,626,64,sea,14)
box(917,147,626,64,orange,14)
t(370,179,'طرح‌وارهٔ نویسنده',30,white)
t(1230,179,'طرح‌وارهٔ خواننده',30,white)
writer_fields=['userName: string','favoriteNumber: long','interests: array','photoURL: string']
reader_fields=['userName: string','favoriteNumber: long','interests: array','userID: long (default = 0)']
for i,line in enumerate(writer_fields):
    t(370,260+i*55,line,25,ink,False)
for i,line in enumerate(reader_fields):
    t(1230,260+i*55,line,25,ink,False)
for y in (260,315,370):
    arrow(710,890,y,sea)
t(800,175,'تطبیق با نام',22,sea)
t(370,491,'نشانی عکس نادیده گرفته می‌شود',22,orange)
t(1230,491,'شناسه مقدار پیش‌فرض می‌گیرد',22,sea)
box(45,520,1510,230,mint,18)
t(800,560,'قالب نگهداری یا بازیابی طرح‌وارهٔ نویسنده',29,sea)
for x,title,desc in [
    (70,'فایل بزرگ','طرح‌واره یک‌بار در ابتدای فایل'),
    (570,'پایگاه داده','شمارهٔ نسخه در ابتدای هر رکورد'),
    (1070,'اتصال شبکه','مذاکره دربارهٔ نسخه هنگام اتصال')
]:
    box(x,600,450,112,white,14)
    t(x+225,632,title,25,ink)
    t(x+225,675,desc,21,sea,False)
save('05-05')

# Four practical benefits of schema-based binary encodings.
start(700)
card(16,15,1568,670,'مزیت‌های کدگذاری باینری مبتنی بر طرح‌واره',sea,38)
benefits=[
    (45,140,'فشردگی بیشتر','حذف نام فیلدها از دادهٔ کدگذاری‌شده',sea),
    (825,140,'مستندسازی معتبر','طرح‌وارهٔ لازم برای کدگشایی، مستندات را به‌روز نگه می‌دارد',ink),
    (45,390,'بررسی سازگاری','آزمودن تغییرات طرح‌واره پیش از استقرار',ink),
    (825,390,'تولید کد','کنترل نوع داده در زمان کامپایل',sea)
]
for x,y,title,desc,color in benefits:
    box(x,y,730,210,white,18)
    box(x+12,y+12,706,68,color,14)
    t(x+365,y+46,title,30,white)
    t(x+365,y+145,desc,24,ink,False)
t(800,645,'تعداد قالب‌های طرح‌وارهٔ هم‌زمان را کم نگه دارید تا عملیات ساده بماند.',24,orange,False)
save('05-06')

# Common dataflow paths between processes.
start(690)
card(16,15,1568,660,'جریان داده میان فرایندها',sea,40)
box(55,160,360,165,mint,18)
box(620,160,360,165,sand,18)
box(1185,160,360,165,mint,18)
t(235,220,'فرایند نویسنده',31,ink)
t(235,270,'کدگذاری',25,sea)
t(800,220,'دنبالهٔ بایت‌ها',31,ink)
t(800,270,'ذخیره یا انتقال',25,orange)
t(1365,220,'فرایند خواننده',31,ink)
t(1365,270,'کدگشایی',25,sea)
arrow(430,600,240,sea)
arrow(995,1165,240,sea)
for x,title,desc in [
    (45,'پایگاه داده','نوشتن و خواندن'),
    (435,'فراخوانی سرویس','درخواست و پاسخ'),
    (825,'گردش کار','اجرای مرحله‌ای'),
    (1215,'پیام ناهمگام','صف یا رویداد')
]:
    box(x,420,340,150,white,16)
    t(x+170,462,title,27,sea)
    t(x+170,520,desc,24,ink,False)
t(800,630,'سازگاری به رابطهٔ میان نویسندهٔ داده و خوانندهٔ آن بستگی دارد.',25,ink,False)
save('05-07')

# Database values outlive application versions; archival copies use a consistent schema.
start(760)
card(16,15,1568,730,'پایگاه داده: داده از کد بیشتر عمر می‌کند',sea,38)
box(45,135,1510,300,white,18)
t(800,180,'داده‌های نوشته‌شده در زمان‌های متفاوت',30,sea)
timeline=[(160,'۵ سال پیش','کد قدیمی',ink),(520,'ماه گذشته','نسخهٔ میانی',sea),(880,'امروز','کد جدید',orange),(1240,'آینده','خوانندهٔ جدید',ink)]
for x,date,version,color in timeline:
    box(x-120,250,240,105,mint if color==sea else sand,14)
    t(x,280,date,25,color)
    t(x,325,version,23,ink)
for x in (280,640,1000):
    arrow(x,x+100,300,sea)
box(45,475,700,200,mint,18)
box(855,475,700,200,sand,18)
t(395,520,'مهاجرت و یکپارچه‌سازی',28,sea)
t(395,580,'بازنویسی تدریجی دادهٔ قدیمی',24,ink,False)
t(1205,520,'ذخیره‌سازی آرشیوی',28,orange)
t(1205,580,'نسخهٔ یکدست با طرح‌وارهٔ جدید',24,ink,False)
t(1205,632,'Avro Object Container / Parquet',25,ink,False)
save('05-08')

# Both outcomes are indistinguishable to the waiting caller.
start(630)
for x,title,received in [(16,'درخواست گم می‌شود',False),(810,'پاسخ گم می‌شود',True)]:
    card(x,15,774,596,title,sea if received else ink)
    t(x+140,155,'کلاینت',34)
    t(x+634,155,'سرور',34)
    for col in (140,634):
        c.D.line((x+col,198,x+col,456), fill=ink,width=5)
    t(x+386,211,'درخواست',29)
    if received:
        arrow(x+140,x+634,255,sea)
        t(x+386,319,'انجام عملیات',34,sea)
        c.D.line((x+634,392,x+390,392),fill=orange,width=7)
        t(x+524,430,'پاسخ',28,orange)
    else:
        c.D.line((x+140,255,x+390,255),fill=orange,width=7)
        t(x+386,319,'عملیات انجام نمی‌شود',32,ink)
    y=392 if received else 255
    for dy in (-16,16):
        c.D.line((x+371,y+dy,x+403,y-dy),fill=orange,width=8)
    box(x+42,485,690,92,sand)
    t(x+387,531,'پایان مهلت انتظار کلاینت',36,orange)
save('05-09')


# Message broker queue/topic patterns and distributed actors.
start(760)
card(16,15,1568,730,'معماری رویدادمحور: صف، موضوع و کنشگر',sea,38)
box(45,135,720,340,white,18)
box(835,135,720,340,white,18)
box(57,147,696,64,sea,14)
box(847,147,696,64,orange,14)
t(405,180,'صف پیام: یک مصرف‌کننده',29,white)
t(1195,180,'موضوع پیام: همهٔ مشترکان',29,white)
box(100,265,190,75,mint,12); t(195,302,'فرستنده',26,ink)
box(355,265,170,75,sand,12); t(440,302,'صف',26,ink)
box(595,235,130,62,mint,10); t(660,266,'مصرف‌کننده A',20,ink)
box(595,325,130,62,mint,10); t(660,356,'مصرف‌کننده B',20,ink)
arrow(295,350,302,sea); arrow(535,585,266,sea)
box(885,265,170,75,mint,12); t(970,302,'فرستنده',26,ink)
box(1110,265,170,75,sand,12); t(1195,302,'موضوع',26,ink)
box(1370,225,150,58,mint,10); t(1445,254,'مشترک A',21,ink)
box(1370,310,150,58,mint,10); t(1445,339,'مشترک B',21,ink)
box(1370,395,150,58,mint,10); t(1445,424,'مشترک C',21,ink)
arrow(1060,1100,302,sea); arrow(1285,1360,254,orange); arrow(1285,1360,339,orange); arrow(1285,1360,424,orange)
box(45,515,1510,150,mint,16)
t(800,555,'کنشگرها وضعیت محلی خود را نگه می‌دارند و با پیام‌های ناهمگام ارتباط برقرار می‌کنند.',25,sea)
t(800,615,'در ارتباط میان گره‌ها، پیام به بایت کدگذاری و در مقصد کدگشایی می‌شود.',24,ink,False)
save('05-11')

# Chapter five summary: encodings and dataflow modes.
start(760)
card(16,15,1568,730,'خلاصهٔ فصل پنجم: قالب‌های داده و مسیرهای جریان',sea,38)
for x,title,desc,color in [
    (45,'مختص زبان','وابسته به یک زبان؛ سازگاری محدود',ink),
    (565,'قالب متنی','JSON، XML و CSV؛ خوانا و فراگیر',sea),
    (1085,'باینری مبتنی بر طرح‌واره','Protocol Buffers و Avro؛ فشرده و سازگارپذیر',orange)
]:
    box(x,145,470,145,white,16)
    box(x+10,155,450,52,color,12)
    t(x+235,181,title,25,white)
    t(x+235,250,desc,22,ink,False)
t(800,360,'سه مسیر اصلی جریان داده',30,sea)
for x,title,desc in [
    (70,'پایگاه داده','نویسنده → ذخیره → خواننده'),
    (575,'REST و RPC','کلاینت → سرور → کلاینت'),
    (1080,'رویدادمحور','فرستنده → کارگزار → گیرنده')
]:
    box(x,420,450,175,mint,16)
    t(x+225,462,title,28,ink)
    t(x+225,535,desc,23,sea,False)
t(800,665,'اصل مشترک: سازگاری با گذشته و آینده، ارتقای تدریجی و حفظ داده در گذر زمان.',24,orange,False)
save('05-12')
