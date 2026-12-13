"""Reading diagrams for chapter four."""
from cloud import start, box, label as t, arrow, white, ink, sea, mint, orange, sand
import cloud as c


def save(name):
    c.im.save(f"figures/{name}.png", optimize=True)


def card(x, y, w, h, title, color=ink, size=36):
    box(x, y, w, h, white, 22)
    box(x + 12, y + 12, w - 24, 78, color, 16)
    t(x + w // 2, y + 50, title, size, white)

start(440)
for x,name,color in [(20,'Log',sea),(810,'B-Tree',ink)]:
    card(x,15,770,410,name,color)
    t(x+385,158,'افزودن نسخهٔ تازه' if x==20 else 'به‌روزرسانی درجا',38)
    box(x+42,220,285,120,sand)
    t(x+185,280,'42 : A',40,orange)
    arrow(x+342,x+423,280)
    box(x+436,220,292,120,mint)
    t(x+582,280,'42 : B',40,sea)
    t(x+385,382,'دو رکورد' if x==20 else 'یک رکورد',32)
save('04-00')

start(520)
card(18,15,1564,490,'db_get 42')
for i,(key,place,why) in enumerate([('12','Big Ben, London Eye','کلید دیگر'),('42','Golden Gate Bridge','مقدار قدیمی'),('42','Exploratorium','آخرین مقدار')]):
    y=176+i*124
    box(49,y-53,1502,106,('#EFF4F7',sand,mint)[i])
    t(150,y,key,44)
    t(660,y,place,40)
    t(1310,y,why,39,(ink,orange,sea)[i])
save('04-01')

# The four numbered figures are the original diagrams from the supplied edition.
start(520)
card(16,15,772,490,'یکپارچه‌سازی بر اساس اندازه',sea)
card(812,15,772,490,'یکپارچه‌سازی سطح‌بندی‌شده',ink)
for i in range(4):
    box(43+i*182,143,171,91,sand)
    t(128+i*182,188,'256 MB',31,orange)
t(402,295,'ادغام و حذف داده‌های زائد',35)
box(49,358,706,100,mint)
t(402,408,'898 MB',43,sea)
t(909,188,'L0',38)
box(991,143,538,91,sand)
t(1260,188,'تازه‌ترین داده‌ها',34,orange)
t(1198,295,'تقسیم بر اساس بازهٔ کلید',35)
t(909,408,'L1',38)
for x,r in [(991,'a - m'),(1270,'n - z')]:
    box(x,358,259,100,mint)
    t(x+129,408,r,40,sea)
save('04-02-5')

# Illustrative subsets of pages, not to scale.
start(625)
for x,title,valid in [(16,'همهٔ داده‌ها حذف شده‌اند',()),(812,'بلوک مختلط',(1,3,6))]:
    card(x,15,772,590,title,sea if not valid else ink)
    for i in range(8):
        box(x+32+i*89,156,82,110,mint if i in valid else sand,10)
        t(x+73+i*89,211,str(i+1),36,sea if i in valid else orange)
    t(x+386,327,'صفحهٔ معتبر ندارد' if not valid else 'صفحه‌های معتبر ۲، ۴ و ۷',35)
    if valid:
        for j,i in enumerate(valid):
            box(x+225+j*110,382,100,76,mint,12)
            t(x+275+j*110,420,str(i+1),34,sea)
    else:
        t(x+386,420,'بدون جابه‌جایی',34,sea)
    t(x+386,530,'پاک کردن کل بلوک' if not valid else 'ابتدا انتقال، سپس پاک کردن بلوک',34)
save('04-04')
def flow(y,title,left,right,color):
    box(16,y,1568,152,white)
    box(34,y+14,430,124,color)
    t(249,y+76,title,34,white)
    t(687,y+76,left,38)
    arrow(890,1060,y+76,color)
    t(1320,y+76,right,38)
start(465)
box(16,15,1568,91,ink)
t(800,60,'SQL',44,white)
for x,name,query,detail,color in [(16,'OLTP','WHERE id = 7','یافتن یک سفارش',sea),(812,'OLAP','SUM(amount)','محاسبهٔ مجموع فروش',orange)]:
    card(x,132,772,318,name,color)
    t(x+386,290,query,41,color)
    t(x+386,386,detail,38)
save('04-08')

start(690)
box(16,14,1568,104,ink)
t(800,66,'SELECT SUM(amount) FROM orders',43,white)
flow(142,'فهرست داده‌ها','orders','یافتن جدول',sea)
flow(322,'قالب جدول','Iceberg','طرح‌واره و فایل‌ها',ink)
flow(502,'قالب ذخیره‌سازی','Parquet','خواندن ردیف‌ها',orange)
save('04-09')
