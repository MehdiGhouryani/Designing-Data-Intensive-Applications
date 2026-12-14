"""Chapter eight transaction diagrams."""
from cloud import start, box, label as t, white, ink, sea, mint, orange, sand
import cloud as c


def save(name):
    c.im.save(f"figures/{name}.png", optimize=True)


def card(x, y, w, h, title, color=ink, size=34):
    box(x, y, w, h, white, 18)
    box(x + 10, y + 10, w - 20, 66, color, 14)
    t(x + w // 2, y + 43, title, size, white)


# Transaction boundary: all operations commit or all are aborted.
start(620)
card(16,15,1568,590,'مرز تراکنش و اصل همه یا هیچ',sea,38)
box(100,150,1400,95,white,14); t(800,195,'شروع تراکنش',30,ink)
box(180,300,360,100,mint,14); t(360,350,'خواندن و نوشتن',27,ink)
box(1060,300,360,100,sand,14); t(1240,350,'بررسی قواعد و خطاها',25,ink)
c.D.line((540,350,1050,350),sea,width=5)
box(260,475,420,80,mint,12); t(470,515,'ثبت نهایی: همهٔ تغییرها',24,ink)
box(900,475,420,80,orange,12); t(1110,515,'لغو: هیچ تغییری باقی نمی‌ماند',22,white)
c.D.line((800,245,470,465),sea,width=4)
c.D.line((800,245,1110,465),orange,width=4)
save('08-00')

# Transaction history: System R, NoSQL, and NewSQL.
start(620)
card(16,15,1568,590,'تکامل رویکردها به تراکنش',sea,38)
for x,title,year,desc,color in [
    (55,'System R','۱۹۷۵','تراکنش‌های رابطه‌ای و SQL',sea),
    (565,'NoSQL','اواخر دههٔ ۲۰۰۰','مدل‌های دادهٔ جدید؛ تضمین‌های ضعیف‌تر',orange),
    (1075,'NewSQL','دههٔ ۲۰۱۰','مقیاس‌پذیری همراه با تراکنش‌های ACID',ink)
]:
    box(x,170,470,300,white,14)
    box(x+10,180,450,62,color,12); t(x+235,210,title,29,white)
    t(x+235,300,year,25,sea)
    t(x+235,385,desc,22,ink,False)
c.D.line((525,320,555,320),sea,width=5)
c.D.polygon([(555,320),(535,306),(535,334)],sea)
c.D.line((1035,320,1065,320),sea,width=5)
c.D.polygon([(1065,320),(1045,306),(1045,334)],sea)
box(150,515,1260,50,sand,10); t(780,540,'تراکنش‌ها ابزار مدل‌سازی خطا و هم‌روندی‌اند؛ انتخاب آن‌ها به نیاز برنامه بستگی دارد.',22,ink,False)
save('08-01')

# Four ACID properties.
start(620)
card(16,15,1568,590,'چهار ویژگی ACID',sea,38)
for x,y,title,desc,color in [
    (75,145,'A • اتمی‌بودن','همهٔ تغییرها ثبت می‌شوند یا هیچ‌کدام',sea),
    (825,145,'C • سازگاری','ناورداهای برنامه حفظ می‌شوند',orange),
    (75,350,'I • جداسازی','تراکنش‌های هم‌زمان تداخل نامعتبر ندارند',ink),
    (825,350,'D • دوام','تغییرهای ثبت‌شده پس از خرابی باقی می‌مانند',mint)
]:
    box(x,y,700,165,white,14)
    box(x+10,y+10,680,58,color,12); t(x+350,y+39,title,27,white)
    t(x+350,y+112,desc,23,ink,False)
save('08-02')

# Lost update: two clients read 42 and both write 43.
start(620)
card(16,15,1568,590,'شرط رقابتی: به‌روزرسانی ازدست‌رفته',sea,36)
box(80,140,650,360,white,14); box(870,140,650,360,white,14)
box(90,150,630,58,sea,12); t(405,179,'کلاینت A',26,white)
box(880,150,630,58,orange,12); t(1195,179,'کلاینت B',26,white)
t(405,265,'می‌خواند: ۴۲',29,ink)
t(1195,265,'می‌خواند: ۴۲',29,ink)
t(405,340,'می‌نویسد: ۴۳',29,sea)
t(1195,340,'می‌نویسد: ۴۳',29,orange)
box(360,420,880,65,sand,12); t(800,452,'مقدار نهایی ۴۳ است؛ در حالی که نتیجهٔ درست ۴۴ بود.',25,ink)
save('08-02-race')


# Multi-object transaction keeps an email and unread counter in sync.
start(620)
card(16,15,1568,590,'تراکنش چندشیئی: ایمیل و شمارندهٔ خوانده‌نشده',sea,34)
box(70,145,660,340,white,14); box(870,145,660,340,white,14)
box(80,155,640,58,sea,12); t(400,184,'تراکنش ۱: درج ایمیل',26,white)
box(880,155,640,58,orange,12); t(1200,184,'تراکنش ۲: خواندن صندوق',26,white)
box(150,260,500,70,mint,10); t(400,295,'ایمیل جدید ثبت می‌شود',23,ink)
box(150,365,500,70,sand,10); t(400,400,'شمارنده هنوز افزایش نیافته',22,ink)
box(950,260,500,70,sand,10); t(1200,295,'فهرست: یک ایمیل خوانده‌نشده',22,ink)
box(950,365,500,70,orange,10); t(1200,400,'شمارنده: صفر',23,white)
box(200,520,1200,55,mint,10); t(800,547,'جداسازی تضمین می‌کند کاربر یا هر دو تغییر را ببیند یا هیچ‌کدام را.',22,ink,False)
save('08-03')

# Atomic rollback if the unread-counter update fails.
start(620)
card(16,15,1568,590,'اتمی‌بودن: بازگردانی همهٔ نوشتن‌ها پس از خطا',sea,34)
box(120,150,420,100,mint,12); t(330,200,'۱. درج ایمیل',27,ink)
box(1060,150,420,100,sand,12); t(1270,200,'۲. افزایش شمارنده',25,ink)
c.D.line((540,200,1050,200),sea,width=5)
box(550,325,500,95,orange,14); t(800,372,'خطا در به‌روزرسانی شمارنده',26,white)
c.D.line((1270,250,950,315),orange,width=5)
box(300,485,1000,70,sand,12); t(800,520,'لغو تراکنش: درج ایمیل نیز بازگردانده می‌شود',25,ink)
c.D.line((800,420,800,475),orange,width=5)
save('08-03-atomic')

# Single-object atomicity and conditional writes.
start(620)
card(16,15,1568,590,'اتمی‌بودن و نوشتن شرطی در سطح یک شیء',sea,34)
box(70,150,690,380,white,14); box(840,150,690,380,white,14)
box(80,160,670,58,sea,12); t(415,189,'نوشتن یک سند JSON',26,white)
box(850,160,670,58,orange,12); t(1185,189,'نوشتن شرطی با CAS',26,white)
box(170,275,490,75,mint,10); t(415,312,'مقدار قبلی یا مقدار جدید',24,ink)
t(415,400,'هرگز سند نیمه‌نوشته دیده نمی‌شود',21,sea,False)
box(930,275,510,75,sand,10); t(1185,312,'مقدار مورد انتظار + مقدار تازه',22,ink)
box(1020,395,330,60,mint,10); t(1185,425,'شرط برقرار: نوشتن',22,ink)
box(1020,465,330,45,orange,10); t(1185,487,'شرط نقض: رد نوشتن',19,white)
save('08-03-single')
