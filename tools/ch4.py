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


# Column-oriented storage: compare row and column layouts.
start(700)
t(800,58,'تفاوت ذخیره‌سازی سطری و ستونی',44)
t(800,112,'پرس‌وجوی تحلیلی فقط تاریخ، محصول و تعداد را لازم دارد',30)
card(16,145,772,500,'ذخیره‌سازی سطری',sea)
card(812,145,772,500,'ذخیره‌سازی ستونی',ink)
headers=['تاریخ','محصول','تعداد','قیمت']
xs=[105,285,465,645]
for x,h in zip(xs,headers): t(x,245,h,28,white if False else ink)
rows=[('۰۱/۰۱','۳۰','۳','۱۲۰'),('۰۱/۰۱','۳۱','۲','۸۰'),('۰۱/۰۲','۳۰','۴','۱۶۰'),('۰۱/۰۳','۶۹','۱','۴۰')]
for i,row in enumerate(rows):
    y=310+i*72
    for j,(x,value) in enumerate(zip(xs,row)):
        box(x-72,y-27,144,54,mint if j<3 else sand,10)
        t(x,y,value,27,ink)
# The same rows, grouped by column on the right.
colxs=[925,1100,1275,1450]
for x,h in zip(colxs,headers): t(x,245,h,28,ink)
for j,x in enumerate(colxs):
    for i,row in enumerate(rows):
        y=310+i*72
        box(x-63,y-27,126,54,mint if j<3 else sand,10)
        t(x,y,row[j],27,ink)
t(402,610,'برای هر ردیف، همهٔ ستون‌ها خوانده می‌شوند',27,sea)
t(1198,610,'فقط ستون‌های موردنیاز خوانده می‌شوند',27,sea)
t(800,670,'شمارهٔ ردیف در همهٔ ستون‌ها یکسان می‌ماند',28)
save('04-10')

# Bitmap encoding and run-length compression.
start(720)
card(16,15,1568,680,'بیت‌نقشه؛ یک بیت برای هر ردیف')
t(800,150,'مقدارهای ستون شناسهٔ محصول',30,sea)
values=['30','31','30','69','31','30','69','31']
x0=410; step=132
for i,value in enumerate(values):
    x=x0+i*step
    box(x-47,180,94,62,sand,10)
    t(x,211,value,28,ink)
t(150,211,'ردیف',26,ink)
for i in range(8): t(x0+i*step,268,str(i+1),23,ink)
bitmaps=[('محصول ۳۰',[1,0,1,0,0,1,0,0]),('محصول ۳۱',[0,1,0,0,1,0,0,1]),('محصول ۶۹',[0,0,0,1,0,0,1,0])]
for row,(name,bits) in enumerate(bitmaps):
    y=330+row*83
    t(150,y,name,25,ink)
    for i,bit in enumerate(bits):
        x=x0+i*step
        box(x-47,y-27,94,54,mint if bit else sand,9)
        t(x,y,str(bit),27,sea if bit else orange)
t(800,605,'نمونهٔ فشرده‌سازی دنباله‌ای برای محصول ۳۰',27,sea)
t(800,647,'۱ یک، ۱ صفر، ۱ یک، ۲ صفر، ۱ یک، ۲ صفر',25,ink)
save('04-10-bitmap')

# Batch writes to immutable columnar files and combined reads.
start(650)
t(800,58,'مسیر نوشتن و خواندن در ذخیره‌ساز ستونی',42)
card(16,120,370,250,'نوشتن‌های تازه',sea)
box(52,245,298,88,sand,14)
t(201,289,'ردیف‌های تازه',28,ink)
arrow(390,430,290,sea)
card(430,120,370,250,'بافر سطری در حافظه',ink)
box(466,245,298,88,mint,14)
t(615,289,'داده‌های مرتب‌شده',27,ink)
arrow(804,844,290,sea)
card(844,120,330,250,'ادغام دسته‌ای',orange)
box(878,245,262,88,sand,14)
t(1009,289,'نوشتن یک‌جا',27,ink)
arrow(1178,1220,290,orange)
card(1220,120,364,250,'فایل‌های ستونی',sea)
box(1255,245,294,88,mint,14)
t(1402,289,'تغییرناپذیر روی دیسک',26,ink)
t(800,430,'مسیر خواندن',32,sea)
box(60,475,340,105,white,18)
t(230,528,'پرس‌وجوی تحلیلی',28,ink)
arrow(405,470,528,sea)
box(480,475,650,105,mint,18)
t(805,510,'داده‌های ستونی روی دیسک',27,ink)
t(805,550,'به‌علاوهٔ تغییرهای تازه در حافظه',25,ink)
arrow(1135,1200,528,sea)
box(1210,475,330,105,sand,18)
t(1375,528,'ترکیب و پاسخ',28,ink)
t(800,620,'موتور پرس‌وجو تفاوت این دو منبع را از تحلیلگر پنهان می‌کند',26)
save('04-10-write')


# Query compilation versus vectorized processing.
start(760)
t(800,58,'دو راه برای اجرای سریع پرس‌وجو',42)
card(16,125,772,435,'کامپایل پرس‌وجو',sea)
card(812,125,772,435,'پردازش برداری',ink)
# Compilation pipeline.
for x,label,color in [(62,'پرس‌وجوی SQL',sand),(245,'تولید کد',mint),(428,'کد ماشین',sand),(611,'اجرای عملگر',mint)]:
    box(x,265,150,94,color,14)
    t(x+75,312,label,27,ink)
arrow(215,245,312,sea); arrow(398,428,312,sea); arrow(581,611,312,sea)
t(402,455,'کد تولیدشده روی دادهٔ ستونی اجرا می‌شود',25,sea)
# Vectorized pipeline: two columns become bitmaps, then are combined.
for y,title,detail in [(245,'ستون محصول','برابری با موز'),(355,'ستون فروشگاه','برابری با فروشگاه')]:
    box(842,y-34,190,68,sand,12)
    t(937,y,title,25,ink)
    arrow(1037,1080,y,sea)
    box(1082,y-34,190,68,mint,12)
    t(1177,y,detail,24,ink)
    arrow(1277,1320,y,sea)
    box(1322,y-34,220,68,sand,12)
    t(1432,y,'بیت‌نقشه',25,ink)
box(1090,445,190,66,sea,12)
t(1185,478,'AND',30,white)
c.D.line((1432,279,1380,430),fill=orange,width=5)
c.D.line((1432,389,1380,430),fill=orange,width=5)
c.D.polygon([(1380,440),(1367,420),(1393,420)],fill=orange)
c.D.line((1432,511,1432,520),fill=sea,width=5)
c.D.polygon([(1432,530),(1420,512),(1444,512)],fill=sea)
box(1322,530,220,48,mint,12)
t(1432,554,'ردیف‌های منطبق',22,sea)
# CPU characteristics.
t(800,600,'ویژگی‌های پردازندهٔ امروزی',28,ink)
for x,label,color in [(40,'دسترسی ترتیبی',mint),(435,'حلقه‌های فشرده',sand),(830,'موازی‌سازی و SIMD',mint),(1225,'کار روی دادهٔ فشرده',sand)]:
    box(x,635,335,92,color,14)
    t(x+167,681,label,24,ink)
save('04-11')


# Virtual versus materialized views.
start(660)
t(800,58,'نمای مجازی در برابر نمای مادی‌شده',42)
card(16,120,772,450,'نمای مجازی',sea)
card(812,120,772,450,'نمای مادی‌شده',ink)
box(60,260,190,90,sand,14); t(155,305,'دادهٔ اصلی',27,ink)
arrow(252,300,305,sea)
box(302,260,220,90,mint,14); t(412,305,'اجرای پرس‌وجو',27,ink)
arrow(524,560,305,sea)
box(562,260,190,90,sand,14); t(657,305,'نتیجه',27,ink)
t(402,465,'پرس‌وجو هنگام هر بار خواندن اجرا می‌شود',25,sea)
box(850,260,170,90,sand,14); t(935,305,'دادهٔ اصلی',26,ink)
arrow(1022,1050,305,sea)
box(1052,260,190,90,mint,14); t(1147,305,'محاسبهٔ پیشین',26,ink)
arrow(1244,1270,305,sea)
box(1272,260,260,90,sand,14); t(1402,305,'نتیجهٔ ذخیره‌شده',26,ink)
t(1198,465,'خواندن سریع‌تر؛ به‌روزرسانی پس از تغییر داده',24,sea)
t(800,620,'نمای مادی‌شده هزینهٔ نوشتن و نگهداری بیشتری دارد',27,ink)
save('04-12')

# A two-dimensional data cube with totals along both dimensions.
start(700)
card(16,15,1568,670,'مکعب داده با دو بُعد تاریخ و محصول')
t(800,150,'مقدار هر خانه: مجموع فروش برای ترکیب تاریخ و محصول',28,sea)
xcols=[470,690,910,1190]
headers=['محصول ۳۰','محصول ۳۱','محصول ۳۲','جمع تاریخ']
for x,label in zip(xcols,headers):
    box(x-86,190,172,62,sea,12)
    t(x,221,label,24,white)
dates=[('۱۴۰۴/۰۱/۰۱',['۱۲۰','۸۰','۴۰','۲۴۰']),('۱۴۰۴/۰۱/۰۲',['۱۰۰','۹۰','۶۰','۲۵۰']),('۱۴۰۴/۰۱/۰۳',['۱۴۰','۷۰','۳۰','۲۴۰'])]
for i,(date,values) in enumerate(dates):
    y=300+i*90
    box(205,y-32,170,64,ink,12)
    t(290,y,date,24,white)
    for j,(x,value) in enumerate(zip(xcols,values)):
        box(x-86,y-32,172,64,mint if j<3 else sand,12)
        t(x,y,value,27,ink)
box(205,580,170,64,sea,12); t(290,612,'جمع محصول',23,white)
for x,value in zip(xcols,['۳۶۰','۲۴۰','۱۳۰','۷۳۰']):
    box(x-86,580,172,64,sand,12); t(x,612,value,27,ink)
t(800,670,'جمع ردیف‌ها فروش هر تاریخ و جمع ستون‌ها فروش هر محصول را نشان می‌دهد',24,sea)
save('04-12-cube')


# Concatenated indexes versus multidimensional spatial indexes.
start(700)
t(800,58,'نمایهٔ الحاقی در برابر نمایهٔ مکانی',42)
card(16,125,700,535,'نمایهٔ الحاقی',sea)
card(740,125,844,535,'نمایهٔ مکانی دوبُعدی',ink)
t(365,225,'نام خانوادگی، سپس نام',28,sea)
phone=[('احمدی','آوا'),('احمدی','ندا'),('محمدی','آوا'),('محمدی','رضا')]
for i,(last,first) in enumerate(phone):
    y=295+i*68
    box(85,y-25,560,52,mint if i<2 else sand,10)
    t(260,y,last,27,ink); t(490,y,first,27,ink)
t(365,585,'جست‌وجوی نام خانوادگی: پیشوند مرتب‌شده',24,sea)
# Coordinate grid on the right.
x1,y1,x2,y2=900,250,1515,555
for i in range(7):
    x=x1+i*95
    c.D.line((x,y1,x,y2),fill='#D5E1E8',width=2)
for i in range(5):
    y=y1+i*76
    c.D.line((x1,y,x2,y),fill='#D5E1E8',width=2)
c.D.rectangle((1080,325,1375,480),outline=orange,width=6)
for x,y,inside in [(1030,290,False),(1140,355,True),(1220,420,True),(1310,375,True),(1410,450,False),(1460,300,False),(1000,510,False)]:
    color=sea if inside else orange
    c.D.ellipse((x-11,y-11,x+11,y+11),fill=color)
t(1200,220,'محدودهٔ انتخاب‌شده',25,orange)
t(1120,605,'فیلتر هم‌زمان روی عرض و طول جغرافیایی',25,sea)
save('04-13')


# Full-text inverted index, postings intersection, and trigram matching.
start(700)
t(800,58,'نمایهٔ وارونه و جست‌وجوی زیررشته',42)
card(16,125,772,535,'نمایهٔ وارونه و اشتراک واژه‌ها',sea)
card(812,125,772,535,'سه‌تایی‌ها و فاصلهٔ ویرایشی',ink)
t(400,220,'واژه',27,sea)
t(625,220,'شناسهٔ سندها',27,sea)
for i,(word,ids) in enumerate([('سیب','۱، ۲'),('قرمز','۱، ۳'),('گلابی','۳')]):
    y=295+i*82
    box(90,y-30,220,60,mint if i<2 else sand,12)
    t(200,y,word,28,ink)
    box(460,y-30,220,60,white,12)
    t(570,y,ids,27,ink)
box(105,555,575,70,sand,14)
t(392,590,'سیب و قرمز ← سند ۱',27,ink)
t(1200,220,'واژهٔ اصلی',27,sea)
box(930,255,550,72,mint,14)
t(1205,291,'hello',34,ink)
t(1200,370,'سه‌تایی‌ها',27,sea)
for i,gram in enumerate(['hel','ell','llo']):
    x=940+i*185
    box(x,410,150,68,sand,12)
    t(x+75,444,gram,31,ink)
t(1200,525,'یک حرف اختلاف',25,sea)
t(1120,565,'helo',25,ink); t(1300,565,'hello',25,ink)
t(1200,615,'فاصلهٔ ویرایشی برابر ۱ است',25,ink)
save('04-14')


# Semantic embedding space: meaning can be close even when words differ.
start(680)
card(16,15,1568,650,'نزدیکی معنایی در فضای برداری')
t(800,145,'هر نقطه یک سند یا پرس‌وجو را نشان می‌دهد',28,sea)
x1,y1,x2,y2=220,220,1380,545
for i in range(7):
    x=x1+i*193
    c.D.line((x,y1,x,y2),fill='#D5E1E8',width=2)
for i in range(5):
    y=y1+i*80
    c.D.line((x1,y,x2,y),fill='#D5E1E8',width=2)
# Similar documents cluster near the query; labels are kept outside the cluster.
points=[(650,370,orange),(735,340,sea),(770,420,sea),(1190,470,ink)]
for x,y,color in points:
    c.D.ellipse((x-14,y-14,x+14,y+14),fill=color)
box(390,260,220,52,white,10); t(500,286,'پرس‌وجو: بستن حساب',22,orange)
box(740,250,170,52,white,10); t(825,276,'لغو اشتراک',22,sea)
box(760,455,190,52,white,10); t(855,481,'خاتمهٔ قرارداد',22,sea)
box(1080,520,240,52,white,10); t(1200,546,'طرح‌وارهٔ ستاره‌ای',22,ink)
c.D.line((610,286,638,355),fill=orange,width=3)
c.D.line((825,302,741,326),fill=sea,width=3)
c.D.line((855,455,779,433),fill=sea,width=3)
c.D.line((1200,520,1190,486),fill=ink,width=3)
t(800,605,'سندهای نزدیک از نظر معنا ممکن است واژه‌های متفاوتی داشته باشند',25,sea)
save('04-15')

# Comparison of flat, IVF, and HNSW vector indexes.
start(760)
t(800,58,'سه ساختار رایج برای نمایه‌سازی بردارها',42)
card(16,125,500,575,'نمایهٔ تخت',sea)
card(550,125,500,575,'نمایهٔ IVF',ink)
card(1084,125,500,575,'نمایهٔ HNSW',orange)
# Flat: every point is scanned.
for i in range(4):
    for j in range(4):
        x=105+j*92; y=260+i*70
        c.D.ellipse((x-10,y-10,x+10,y+10),fill=orange)
t(266,570,'بررسی همهٔ بردارها',27,sea)
t(266,620,'دقیق، اما کندتر',25,ink)
# IVF: clusters and centroids.
for cx,cy in [(680,300),(890,300),(780,470)]:
    for dx,dy in [(-45,-25),(-15,30),(25,-30),(48,24),(-50,35)]:
        c.D.ellipse((cx+dx-8,cy+dy-8,cx+dx+8,cy+dy+8),fill=mint)
    c.D.ellipse((cx-14,cy-14,cx+14,cy+14),fill=orange)
c.D.ellipse((900,250,930,280),outline=sea,width=5)
t(800,570,'انتخاب چند خوشه برای کاوش',25,ink)
t(800,620,'سریع‌تر؛ نتیجهٔ تقریبی',25,sea)
# HNSW: sparse top graph, denser lower graph.
for layer,(y,coords) in enumerate([
    (260,[(1190,260),(1370,260),(1530,260)]),
    (390,[(1160,390),(1250,390),(1350,390),(1450,390),(1540,390)]),
    (535,[(1140,535),(1200,535),(1260,535),(1320,535),(1380,535),(1440,535),(1500,535),(1560,535)])
]):
    for a,b in zip(coords,coords[1:]):
        c.D.line((a[0],a[1],b[0],b[1]),fill=sea,width=3)
    for x,y0 in coords:
        c.D.ellipse((x-9,y0-9,x+9,y0+9),fill=orange if x==coords[0][0] else mint)
c.D.line((1190,269,1160,381),fill=orange,width=4)
c.D.line((1160,399,1140,526),fill=orange,width=4)
t(1335,620,'حرکت از لایهٔ خلوت به متراکم',23,ink)
save('04-15-indexes')


# Chapter four overview: OLTP, OLAP, and index families.
start(700)
card(16,15,1568,670,'نقشهٔ مفهومی فصل چهارم')
card(40,135,740,340,'سیستم‌های OLTP',sea)
card(820,135,740,340,'سیستم‌های OLAP',ink)
for x,label,color in [(85,'درخواست‌های کوچک',sand),(315,'نمایهٔ کلید',mint),(545,'B-Tree و LSM',sand)]:
    box(x,270,190,86,color,14); t(x+95,313,label,26,ink)
arrow(277,315,313,sea); arrow(507,545,313,sea)
for x,label,color in [(865,'پرس‌وجوهای حجیم',sand),(1095,'ذخیره‌سازی ستونی',mint),(1325,'JIT و پردازش برداری',sand)]:
    box(x,270,190,86,color,14); t(x+95,313,label,25,ink)
arrow(1057,1095,313,sea); arrow(1287,1325,313,sea)
t(800,530,'نمایه‌های جست‌وجوی پیشرفته',30,sea)
for x,label in [(180,'مکانی و چندبُعدی'),(620,'متن کامل'),(1060,'برداری و معنایی')]:
    box(x,575,360,78,mint,14); t(x+180,614,label,27,ink)
t(800,675,'ساختار مناسب به بار کاری و الگوی پرس‌وجو بستگی دارد',24,ink)
save('04-16')
