"""Chapter six replication diagrams."""
from cloud import start, box, label as t, arrow, white, ink, sea, mint, orange, sand
import cloud as c


def save(name):
    c.im.save(f"figures/{name}.png", optimize=True)


def card(x, y, w, h, title, color=ink, size=34):
    box(x, y, w, h, white, 18)
    box(x + 10, y + 10, w - 20, 66, color, 14)
    t(x + w // 2, y + 43, title, size, white)


# Replicas reflect new writes; backups preserve old snapshots.
start(700)
card(16, 15, 760, 660, 'تکثیر: بازتاب تغییرهای تازه', sea, 34)
card(824, 15, 760, 660, 'پشتیبان: بازگشت به گذشته', orange, 34)
for x,label in [(115,'رهبر'),(425,'پیرو ۱'),(425,'پیرو ۲')]:
    pass
box(90, 165, 180, 80, mint, 14); t(180, 205, 'رهبر', 28, ink)
box(470, 145, 180, 80, mint, 14); t(560, 185, 'پیرو ۱', 27, ink)
box(470, 255, 180, 80, mint, 14); t(560, 295, 'پیرو ۲', 27, ink)
arrow(280, 455, 185, sea); arrow(280, 455, 295, sea)
t(375, 245, 'جریان تغییرها', 22, sea)
t(375, 355, 'نسخه‌های به‌روز', 22, ink)
box(880, 165, 250, 80, sand, 14); t(1005, 205, 'وضعیت امروز', 28, ink)
box(1240, 145, 260, 80, mint, 14); t(1370, 185, 'تصویر دیروز', 28, ink)
box(1240, 255, 260, 80, mint, 14); t(1370, 295, 'تصویر هفتهٔ قبل', 26, ink)
arrow(1140, 1220, 185, orange); arrow(1140, 1220, 295, orange)
box(70, 445, 660, 135, sand, 14)
t(400, 490, 'حذف اشتباهی نیز تکثیر می‌شود', 28, orange)
t(400, 545, 'برای بازگردانی، نسخهٔ پشتیبان لازم است', 24, ink, False)
box(875, 445, 660, 135, mint, 14)
t(1205, 490, 'بازگردانی وضعیت گذشته', 28, sea)
t(1205, 545, 'نسخه‌های قدیمی داده حفظ می‌شوند', 24, ink, False)
save('06-00')

# Single-leader replication: writes to leader, reads from leader or followers.
start(700)
card(16, 15, 1568, 660, 'تکثیر تک‌رهبر', sea, 38)
box(90, 150, 280, 110, sand, 14)
t(230, 205, 'کلاینت', 32, ink)
box(650, 120, 300, 120, sea, 16)
t(800, 180, 'رهبر', 34, white)
box(1210, 115, 300, 100, mint, 14)
box(1210, 265, 300, 100, mint, 14)
t(1360, 165, 'پیرو ۱', 29, ink)
t(1360, 315, 'پیرو ۲', 29, ink)
arrow(380, 635, 185, orange)
arrow(960, 1195, 165, sea)
arrow(960, 1195, 315, sea)
t(1080, 205, 'گزارش تکثیر', 22, sea)
t(1080, 355, 'گزارش تکثیر', 22, sea)
box(70, 440, 1460, 130, white, 14)
t(800, 485, 'نوشتن فقط به رهبر می‌رود', 30, orange)
t(800, 535, 'خواندن می‌تواند از رهبر یا پیروها انجام شود', 26, sea, False)
save('06-01')

# Synchronous replication waits for a follower acknowledgment; asynchronous does not.
start(700)
card(16, 15, 1568, 660, 'تکثیر همگام و ناهمگام', sea, 38)
for y,title,color in [(190,'پیروی همگام',sea),(430,'پیروی ناهمگام',orange)]:
    t(800, y-65, title, 30, color)
    for x,name in [(170,'کلاینت'),(590,'رهبر'),(1190,'پیرو')]:
        box(x-100,y-30,200,60,mint if x!=590 else sand,12)
        t(x,y,name,24,ink)
    if y==190:
        arrow(275,485,y,sea); arrow(690,1085,y,sea); c.D.line((1080,y+75,287,y+75),orange,width=7)
        c.D.polygon([(275,y+75),(297,y+59),(297,y+91)],orange)
        t(800,y+40,'رهبر منتظر تأیید پیرو می‌ماند',22,sea)
    else:
        arrow(275,485,y,sea); arrow(690,1085,y,orange)
        c.D.line((1080,y+75,287,y+75),orange,width=7)
        c.D.polygon([(275,y+75),(297,y+59),(297,y+91)],orange)
        t(800,y+40,'رهبر بدون انتظار برای پاسخ ادامه می‌دهد',22,orange)
box(65, 575, 1470, 75, sand, 12)
t(800, 612, 'همگام: دوام بیشتر، اما وابسته به دسترس‌پذیری پیرو؛ ناهمگام: دسترس‌پذیری بیشتر، اما احتمال از دست رفتن نوشتن‌های تکثیرنشده', 22, ink, False)
save('06-02')

# New follower bootstrap and object storage-backed replication.
start(760)
card(16, 15, 1568, 720, 'راه‌اندازی پیرو جدید و ذخیره‌سازی شیءگرا', sea, 36)
steps=[
    (50,'تصویر سازگار','Snapshot'),
    (440,'کپی تصویر','Copy'),
    (830,'بازپخش گزارش','LSN / GTID'),
    (1220,'پیروی آماده','Catch up')
]
for i,(x,title,sub) in enumerate(steps):
    box(x,155,320,140,white,14)
    box(x+10,165,300,52,sea if i<3 else orange,12)
    t(x+160,191,title,24,white)
    t(x+160,255,sub,24,ink,False)
    if i<3: arrow(x+325,x+380,225,sea)
box(55,380,1490,245,mint,16)
t(800,425,'ذخیره‌ساز شیءگرا',30,sea)
box(115,470,360,100,white,12); t(295,520,'تصویرهای دوره‌ای',25,ink)
box(620,470,360,100,white,12); t(800,520,'گزارش تکثیر / WAL',25,ink)
box(1125,470,360,100,white,12); t(1305,520,'دادهٔ پایدار',25,ink)
t(800,590,'گره‌ها می‌توانند از ذخیره‌ساز شیءگرا بازیابی شوند و دادهٔ فعال را در SSD یا حافظه نگه دارند.',23,ink,False)
save('06-03')


# Follower catch-up and leader failover.
start(760)
card(16,15,1568,730,'بازیابی پیرو و واگذاری رهبری',sea,38)
box(45,140,720,340,white,18)
box(835,140,720,340,white,18)
box(57,152,696,62,sea,14); t(405,183,'خرابی پیرو',29,white)
box(847,152,696,62,orange,14); t(1195,183,'خرابی رهبر',29,white)
for x,label in [(100,'رهبر'),(555,'پیرو آفلاین')]:
    box(x,260,180,72,mint,12); t(x+90,296,label,24,ink)
arrow(285,535,296,sea)
t(405,365,'گرفتن گزارش‌های ازدست‌رفته',22,sea)
for x,label in [(900,'رهبر قدیمی'),(1350,'پیرو به‌روز')]:
    box(x,260,180,72,sand,12); t(x+90,296,label,22,ink)
arrow(1090,1330,296,orange)
t(1195,365,'انتخاب و ارتقای رهبر جدید',22,orange)
box(45,530,1510,135,mint,16)
t(800,575,'رهبر جدید باید تا حد امکان به‌روز باشد؛ سپس کلاینت‌ها و پیروهای دیگر به آن هدایت می‌شوند.',25,ink,False)
t(800,625,'مهلت انتظار، مغز دوپاره و نوشتن‌های تکثیرنشده از خطرهای اصلی واگذاری‌اند.',23,orange,False)
save('06-04')

# Three implementations of replication logs.
start(720)
card(16,15,1568,690,'سه روش پیاده‌سازی گزارش تکثیر',sea,38)
for x,title,desc,color in [
    (45,'مبتنی بر دستور','ارسال SQL؛ حساس به ترتیب و توابع غیرقطعی',orange),
    (565,'ارسال WAL','انتقال تغییرهای فیزیکی بلوک‌ها؛ وابسته به موتور',ink),
    (1085,'گزارش منطقی','ثبت تغییرهای سطرها؛ مستقل‌تر از موتور ذخیره‌سازی',sea)
]:
    box(x,170,470,340,white,18)
    box(x+10,180,450,70,color,12)
    t(x+235,215,title,29,white)
    if x==45:
        for i,label in enumerate(['INSERT / UPDATE','NOW() / RAND()','ترتیب اجرا مهم است']):
            box(x+45,290+i*62,380,48,sand,10); t(x+235,314+i*62,label,21,ink)
    elif x==565:
        for i,label in enumerate(['WAL','بایت و بلوک دیسک','وابستگی به نسخهٔ موتور']):
            box(x+45,290+i*62,380,48,mint,10); t(x+235,314+i*62,label,21,ink)
    else:
        for i,label in enumerate(['INSERT / DELETE','کلید و مقدار ستون‌ها','مناسب CDC و ارتقای نرم‌افزار']):
            box(x+45,290+i*62,380,48,mint,10); t(x+235,314+i*62,label,21,ink)
t(800,610,'گزارش منطقی میان تکثیر، موتور ذخیره‌سازی و سیستم‌های بیرونی جداسازی ایجاد می‌کند.',24,sea,False)
save('06-05')

# Replication lag anomalies: read-your-writes, monotonic reads, consistent prefix.
start(760)
card(16,15,1568,730,'سه ناهنجاری ناشی از تأخیر تکثیر',sea,38)
panels=[
    (45,140,'خواندن نوشته‌های خود','کاربر می‌نویسد؛ پیرو هنوز تغییر را ندیده است.',sea),
    (825,140,'خواندن‌های یکنواخت','کاربر ابتدا دادهٔ جدید و سپس دادهٔ قدیمی می‌بیند.',orange),
    (45,425,'خواندن پیشوندی سازگار','پاسخ پیش از پرسشی دیده می‌شود که علت آن بوده است.',ink),
    (825,425,'راه‌حل‌های نمونه','رهبر، پیروی همگام یا نسخهٔ ثابت برای هر کاربر.',mint)
]
for x,y,title,desc,color in panels:
    box(x,y,730,225,white,16)
    box(x+10,y+10,710,62,color,12)
    t(x+365,y+41,title,27,white)
    t(x+365,y+135,desc,22,ink,False)
t(800,705,'سازگاری نهایی به‌تنهایی تضمین نمی‌کند که تجربهٔ خواندن برای کاربر قابل‌پیش‌بینی باشد.',23,orange,False)
save('06-06')

# Strong consistency versus eventual consistency.
start(700)
card(16,15,1568,670,'انتخاب تضمین سازگاری بر اساس نیاز برنامه',sea,38)
box(55,150,690,380,mint,18)
box(855,150,690,380,sand,18)
box(70,165,660,72,sea,14); t(400,202,'سازگاری قوی',31,white)
box(870,165,660,72,orange,14); t(1200,202,'سازگاری نهایی',31,white)
for y,label in [(300,'خطی‌پذیری و ترتیب واحد'),(380,'تراکنش‌های ACID'),(460,'مدل ساده‌تر برای برنامه')]:
    t(400,y,label,26,ink,False)
for y,label in [(300,'تحمل بهتر قطع شبکه'),(380,'سربار تراکنشی کمتر'),(460,'نیازمند مدیریت تأخیر در برنامه')]:
    t(1200,y,label,25,ink,False)
t(800,610,'NewSQL تلاش می‌کند سازگاری قوی و تراکنش را با مقیاس‌پذیری توزیع‌شده ترکیب کند.',24,sea,False)
save('06-07')
