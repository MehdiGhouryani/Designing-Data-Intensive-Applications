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


# Multi-leader replication across regions and its topology choices.
start(720)
card(16,15,1568,690,'تکثیر چندرهبر در مناطق جغرافیایی',sea,38)
box(55,150,690,330,white,18); box(855,150,690,330,white,18)
box(67,162,666,60,sea,12); t(400,192,'منطقهٔ ۱',28,white)
box(867,162,666,60,orange,12); t(1200,192,'منطقهٔ ۲',28,white)
box(130,275,210,90,mint,12); t(235,320,'رهبر ۱',27,ink)
box(465,275,210,90,sand,12); t(570,320,'پیرو ۱',27,ink)
box(930,275,210,90,mint,12); t(1035,320,'پیرو ۲',27,ink)
box(1265,275,210,90,sand,12); t(1370,320,'رهبر ۲',27,ink)
arrow(350,455,320,sea); arrow(1150,1255,320,orange)
arrow(745,1255,240,sea)
box(70,535,1460,110,mint,14)
t(800,575,'نوشتن در هر منطقه محلی پردازش می‌شود و سپس به رهبران مناطق دیگر تکثیر می‌شود.',25,ink,False)
t(800,615,'این کار تأخیر نوشتن را کاهش می‌دهد، اما حل تعارض و سازگاری را دشوارتر می‌کند.',23,orange,False)
save('06-09')

# Replication topologies: circular, star, and all-to-all.
start(620)
card(16,15,1568,590,'سه توپولوژی تکثیر چندرهبر',sea,38)
for x,title in [(45,'حلقه‌ای'),(565,'ستاره‌ای'),(1085,'همه‌به‌همه')]:
    box(x,140,470,400,white,16)
    box(x+10,150,450,58,sea,12); t(x+235,179,title,27,white)
circle=[(180,300),(340,300),(340,440),(180,440)]
for i,(x,y) in enumerate(circle):
    box(x-48,y-28,96,56,mint,10); t(x,y,str(i+1),25,ink)
for (x1,y1),(x2,y2) in zip(circle,circle[1:]+circle[:1]):
    c.D.line((x1+45,y1,x2-45,y2),sea,width=5)
center=(800,355)
outer=[(650,275),(950,275),(650,445),(950,445)]
box(center[0]-50,center[1]-30,100,60,sand,10); t(center[0],center[1],'رهبر',22,ink)
for i,(x,y) in enumerate(outer):
    box(x-45,y-27,90,54,mint,10); t(x,y,str(i+1),23,ink)
    c.D.line((center[0],center[1],x,y),sea,width=4)
nodes=[(1180,285),(1420,285),(1180,455),(1420,455)]
for i,(x,y) in enumerate(nodes):
    box(x-45,y-27,90,54,mint,10); t(x,y,str(i+1),23,ink)
for i,(x1,y1) in enumerate(nodes):
    for j,(x2,y2) in enumerate(nodes):
        if i<j:
            c.D.line((x1,y1,x2,y2),orange,width=3)
save('06-09-topologies')

# Local-first sync engine across offline devices and remote peers.
start(720)
card(16,15,1568,690,'موتور همگام‌سازی و نرم‌افزار محلی‌محور',sea,36)
for x,title,sub in [
    (55,'تلفن همراه','نسخهٔ محلی'),
    (610,'لپ‌تاپ','نسخهٔ محلی'),
    (1165,'مرورگر همکار','نسخهٔ مشترک')
]:
    box(x,160,380,145,white,16)
    box(x+10,170,360,58,mint,12); t(x+190,199,title,27,ink)
    t(x+190,263,sub,23,sea,False)
box(610,420,380,130,sand,16)
t(800,465,'موتور همگام‌سازی',28,ink)
t(800,515,'ارسال و ادغام تغییرها',22,sea,False)
for x in [245,800,1355]:
    c.D.line((x,305,800,410),sea,width=4)
box(60,590,1480,65,mint,12)
t(800,622,'ویرایش محلی فوراً در رابط کاربری دیده می‌شود؛ تغییرها هنگام اتصال یا بازگشت آنلاین همگام می‌شوند.',23,ink,False)
save('06-10')

# Conflict example and resolution strategies.
start(780)
card(16,15,1568,750,'تعارض نوشتن و روش‌های حل آن',sea,38)
box(45,140,700,230,white,16); box(855,140,700,230,white,16)
box(57,152,676,58,sea,12); t(395,181,'کاربر ۱',27,white)
box(867,152,676,58,orange,12); t(1195,181,'کاربر ۲',27,white)
t(395,260,'عنوان A → B',32,ink)
t(1195,260,'عنوان A → C',32,ink)
arrow(395,800,310,sea)
c.D.line((1195,310,815,310),orange,width=7)
c.D.polygon([(800,310),(822,294),(822,326)],orange)
box(380,400,840,95,sand,14); t(800,448,'تعارض: دو مقدار برای یک فیلد',30,ink)
for x,title,desc,color in [
    (45,'LWW','انتخاب یک مقدار؛ احتمال ازدست‌رفتن نوشتن',orange),
    (565,'ادغام دستی','نگهداری خواهرها و درخواست ادغام',ink),
    (1085,'CRDT / OT','ادغام خودکار و همگرایی نسخه‌ها',sea)
]:
    box(x,545,470,150,white,14)
    box(x+10,555,450,52,color,12); t(x+235,582,title,26,white)
    t(x+235,655,desc,21,ink,False)
save('06-11')

# Conflict-free replicated datatypes and operational transformation.
start(650)
card(16,15,1568,620,'ادغام دو ویرایش هم‌زمان متن',sea,38)
box(70,145,690,130,white,14)
box(840,145,690,130,white,14)
t(415,185,'نسخهٔ اول: درج n در ابتدا',25,sea)
t(1185,185,'نسخهٔ دوم: درج ! در انتها',25,orange)
t(415,235,'ice → nice',32,ink)
t(1185,235,'ice → ice!',32,ink)
box(330,360,940,110,mint,16)
t(800,415,'نتیجهٔ ادغام: nice!',36,ink)
box(70,510,690,90,sand,12); t(415,555,'OT: تبدیل شاخص درج با توجه به عملیات قبلی',21,ink,False)
box(840,510,690,90,sand,12); t(1185,555,'CRDT: شناسهٔ یکتا برای هر نویسه و موقعیت آن',21,ink,False)
save('06-11-crdt')


# Shopping-cart merge conflict: union can resurrect deleted items.
start(560)
card(16,15,1568,530,'ادغام سادهٔ سبد خرید می‌تواند اقلام حذف‌شده را بازگرداند',orange,32)
box(65,135,470,250,white,16)
box(565,135,470,250,white,16)
box(1065,135,470,250,white,16)
box(75,145,450,58,sea,12); t(300,174,'دستگاه ۱',27,white)
box(575,145,450,58,sea,12); t(800,174,'دستگاه ۲',27,white)
box(1075,145,430,58,orange,12); t(1290,174,'پس از ادغام',27,white)
t(300,245,'کتاب + صابون',27,ink)
t(300,315,'حذف کتاب',24,orange)
t(800,245,'DVD + صابون',27,ink)
t(800,315,'حذف DVD',24,orange)
t(1290,245,'کتاب + DVD + صابون',24,ink)
t(1290,315,'هر دو حذف دوباره ظاهر شدند',21,orange)
arrow(540,560,260,sea); arrow(1040,1060,260,sea)
box(80,425,1440,70,sand,12)
t(800,460,'برای ادغام درست، الگوریتم باید حذف‌ها را نیز ثبت کند؛ اجتماع سادهٔ مجموعه‌ها کافی نیست.',23,ink,False)
save('06-11-cart')


# Basic multi-leader replication diagram.
start(620)
card(16,15,1568,590,'تکثیر چندرهبر',sea,38)
box(55,135,690,385,white,18)
box(855,135,690,385,white,18)
box(67,147,666,58,sea,12); t(400,176,'منطقهٔ ۱',27,white)
box(867,147,666,58,orange,12); t(1200,176,'منطقهٔ ۲',27,white)
box(150,270,220,90,mint,12); t(260,315,'رهبر A',28,ink)
box(440,270,220,90,sand,12); t(550,315,'پیرو A',25,ink)
box(940,270,220,90,sand,12); t(1050,315,'پیرو B',25,ink)
box(1230,270,220,90,mint,12); t(1340,315,'رهبر B',28,ink)
arrow(370,440,315,sea); arrow(1160,1230,315,orange)
c.D.line((370,250,1230,250),sea,width=7)
c.D.polygon([(1215,250),(1190,236),(1190,264)],sea)
c.D.line((1230,390,370,390),orange,width=7)
c.D.polygon([(385,390),(410,376),(410,404)],orange)
box(95,565,1410,70,mint,12)
t(800,600,'هر رهبر می‌تواند نوشتن را بپذیرد و تغییرها را به رهبر دیگر تکثیر کند.',23,ink,False)
save('06-08')


# Leaderless replication: parallel writes, quorum reads, and stale replica repair.
start(650)
card(16,15,1568,620,'تکثیر بدون رهبر و ترمیم نسخهٔ قدیمی',sea,36)
box(55,135,260,105,white,14); t(185,170,'کلاینت',28,ink); t(185,210,'نوشتن و خواندن',21,sea,False)
for i,x in enumerate([500,800,1100]):
    box(x-105,135,210,105,white,14)
    box(x-95,145,190,50,mint if i<2 else sand,10)
    t(x,170,'نسخهٔ '+str(i+1),23,ink)
    t(x,210,'پاسخ',20,sea,False)
    c.D.line((315,190,x-110,190),sea,width=5)
    c.D.polygon([(x-115,190),(x-135,177),(x-135,203)],sea)
box(995,280,210,65,orange,12); t(1100,312,'نسخهٔ ۳ قدیمی',21,white)
c.D.line((1100,240,1100,270),orange,width=5)
box(450,390,760,120,mint,14)
t(830,430,'خواندن موازی: انتخاب بالاترین شمارهٔ نسخه',27,ink)
t(830,475,'ترمیم: بازنویسی مقدار جدید روی نسخهٔ قدیمی',23,sea,False)
c.D.line((830,240,830,380),sea,width=5)
save('06-12')

# Quorum intersection for n=5, w=3, r=3.
start(620)
card(16,15,1568,590,'هم‌پوشانی نصاب خواندن و نوشتن',sea,36)
t(800,110,'n = 5    w = 3    r = 3    و شرط w + r > n برقرار است',27,ink)
xs=[300,550,800,1050,1300]
for i,x in enumerate(xs):
    fill=mint if i<3 else white
    if i==2: fill=orange
    box(x-85,230,170,105,fill,14)
    t(x,270,'نسخهٔ '+str(i+1),24,ink if i!=2 else white)
    labels=[]
    if i<3: labels.append('نوشتن')
    if i>=2: labels.append('خواندن')
    t(x,310,' + '.join(labels) if labels else '—',18,ink if i!=2 else white,False)
box(190,390,610,100,mint,14); t(495,440,'مجموعهٔ نوشتن: نسخه‌های ۱، ۲ و ۳',24,ink)
box(800,390,610,100,sand,14); t(1105,440,'مجموعهٔ خواندن: نسخه‌های ۳، ۴ و ۵',24,ink)
box(530,520,540,55,orange,12); t(800,547,'نسخهٔ ۳ نقطهٔ اشتراک دو نصاب است',22,white)
save('06-13')

# Three mechanisms for catching up on missed writes.
start(620)
card(16,15,1568,590,'سه سازوکار جبران نوشتن‌های ازدست‌رفته',sea,34)
for x,title,desc,color in [
    (45,'ترمیم هنگام خواندن','خواندن موازی، تشخیص مقدار کهنه و بازنویسی مقدار جدید',sea),
    (565,'واگذاری مبتنی بر یادداشت','ذخیرهٔ موقت نوشتن‌ها و تحویل آن‌ها پس از بازگشت گره',orange),
    (1085,'همسان‌سازی ضدآنتروپی','مقایسهٔ دوره‌ای نسخه‌ها و کپی کردن داده‌های مفقود',ink)
]:
    box(x,155,470,330,white,16)
    box(x+10,165,450,65,color,12); t(x+235,197,title,24,white)
    t(x+235,300,desc,23,ink,False)
    box(x+65,370,340,65,mint,12); t(x+235,402,'نسخه‌ها به‌روز می‌شوند',21,ink)
save('06-13-repair')


# Single-leader versus leaderless performance.
start(650)
card(16,15,1568,620,'کارایی تکثیر تک‌رهبر و بدون رهبر',sea,36)
box(55,135,690,440,white,16); box(855,135,690,440,white,16)
box(65,145,670,65,sea,12); t(400,178,'تک‌رهبر',29,white)
box(865,145,670,65,orange,12); t(1200,178,'بدون رهبر',29,white)
box(280,260,240,85,mint,12); t(400,302,'رهبر',28,ink)
for x in [190,400,610]:
    c.D.line((400,345,x,420),sea,width=4)
box(95,420,190,80,sand,12); t(190,460,'خواندن / نوشتن',19,ink)
box(305,420,190,80,sand,12); t(400,460,'گلوگاه',21,ink)
box(515,420,190,80,sand,12); t(610,460,'واگذاری رهبری',19,ink)
for x in [1010,1200,1390]:
    box(x-80,260,160,80,mint,12); t(x,300,'نسخه',23,ink)
    c.D.line((1200,210,x,250),orange,width=4)
box(910,420,580,80,sand,12); t(1200,460,'انتخاب پاسخ‌های سریع‌تر؛ بدون واگذاری رهبری',22,ink)
save('06-14')

# Multi-region leaderless write routing and local quorum.
start(650)
card(16,15,1568,620,'انتشار نوشتن در معماری بدون رهبر چندمنطقه‌ای',sea,34)
for x,title,color in [(55,'منطقهٔ محلی',sea),(855,'منطقهٔ دوردست ۱',orange)]:
    box(x,145,690,390,white,16)
    box(x+10,155,670,60,color,12); t(x+345,185,title,27,white)
box(150,285,230,85,mint,12); t(265,327,'هماهنگ‌کننده',24,ink)
for x in [520,680]:
    box(x-70,285,140,85,sand,12); t(x,327,'نسخه',22,ink)
    c.D.line((380,325,x-75,325),sea,width=4)
box(950,285,200,85,mint,12); t(1050,327,'نسخهٔ مرزی',23,ink)
box(1260,285,200,85,sand,12); t(1360,327,'نسخهٔ محلی',23,ink)
c.D.line((380,270,950,270),orange,width=5)
c.D.polygon([(950,270),(925,256),(925,284)],orange)
c.D.line((1150,325,1250,325),orange,width=4)
box(95,570,650,55,mint,12); t(420,597,'نصاب محلی: سریع‌تر، اما احتمال دادهٔ کهنه بیشتر',20,ink)
box(855,570,650,55,sand,12); t(1180,597,'نصاب سراسری: انتظار بیشتر برای مناطق دوردست',20,ink)
save('06-15')


# Concurrent writes arriving in different orders at leaderless replicas.
start(650)
card(16,15,1568,620,'نوشتن‌های هم‌روند و ترتیب‌های متفاوت دریافت',sea,36)
box(70,130,690,95,white,14); t(415,165,'کلاینت A: نوشتن مقدار A',25,sea)
box(840,130,690,95,white,14); t(1185,165,'کلاینت B: نوشتن مقدار B',25,orange)
for i,(x,order,final) in enumerate([
    (270,'A فقط','A'),
    (800,'A سپس B','B'),
    (1330,'B سپس A','A')
]):
    box(x-210,300,420,170,white,14)
    box(x-195,310,390,55,sea,12); t(x,337,'گره '+str(i+1),24,white)
    t(x,410,order,27,ink)
    box(x-130,450,260,55,orange if final=='B' else mint,10)
    t(x,477,'مقدار نهایی: '+final,22,white if final=='B' else ink)
box(170,550,1260,55,sand,12)
t(800,578,'بدون تشخیص تعارض، نسخه‌ها به مقدار نهایی یکسانی همگرا نمی‌شوند.',23,ink,False)
save('06-16')

# Five causal writes to a shopping cart and the remaining concurrent siblings.
start(650)
card(16,15,1568,620,'پنج نوشتن علّی در مثال سبد خرید',sea,34)
for i,(x,title,detail) in enumerate([
    (90,'نسخه ۱','شیر'),
    (380,'نسخه ۲','تخم‌مرغ'),
    (670,'نسخه ۳','شیر + آرد'),
    (960,'نسخه ۴','تخم‌مرغ + شیر + ژامبون'),
    (1250,'نسخه ۵','شیر + آرد + تخم‌مرغ + بیکن')
]):
    box(x,160,250,160,white,12)
    box(x+8,170,234,55,sea if i%2==0 else orange,10)
    t(x+125,198,title,22,white)
    t(x+125,270,detail,20,ink,False)
    if i<4:
        c.D.line((x+250,240,x+285,240),sea,width=4)
        c.D.polygon([(x+285,240),(x+269,230),(x+269,250)],sea)
box(270,390,1020,110,mint,14)
t(780,430,'در هر نوشتن، شمارهٔ نسخهٔ قبلی مشخص می‌کند چه مقدارهایی بازنویسی شوند.',23,ink,False)
t(780,470,'مقدارهای هم‌روند به‌صورت همزاد باقی می‌مانند تا بعداً ادغام شوند.',22,sea,False)
box(380,535,740,55,sand,12); t(750,562,'نتیجه: وابستگی علّی حفظ می‌شود و نوشتن‌ها گم نمی‌شوند.',22,ink)
save('06-16-cart')

# Version-vector dominance and concurrency.
start(620)
card(16,15,1568,590,'مقایسهٔ بردار نسخه و تشخیص هم‌روندی',sea,36)
box(90,160,430,135,mint,14); t(305,205,'V1 = (A:2, B:1)',29,ink)
box(1070,160,430,135,sand,14); t(1285,205,'V2 = (A:1, B:2)',29,ink)
c.D.line((520,225,1070,225),orange,width=5)
t(800,190,'',20,ink)
box(550,320,500,75,orange,12); t(800,357,'هیچ‌کدام دیگری را مغلوب نمی‌کند',24,white)
box(90,455,430,105,white,14); t(305,495,'V3 = (A:3, B:1)',27,ink)
c.D.line((305,455,305,315),sea,width=5)
box(1070,455,430,105,white,14); t(1285,495,'V3 بر V1 غالب است',25,sea)
t(800,585,'بردار نسخه، ترتیب علّی را از نوشتن‌های هم‌روند جدا می‌کند.',23,ink,False)
save('06-16-vectors')

# Summary of the three replication architectures and their purposes.
start(650)
card(16,15,1568,620,'جمع‌بندی سه معماری تکثیر',sea,36)
for x,title,color,lines in [
    (45,'تک‌رهبر',sea,['یک گره همهٔ نوشتن‌ها را می‌پذیرد','پیروها به ترتیب رهبر به‌روز می‌شوند','خواندن از پیرو ممکن است کهنه باشد']),
    (565,'چندرهبر',orange,['چند رهبر می‌توانند بنویسند','تغییرها ناهمگام میان رهبران می‌روند','تعارض نوشتن‌ها باید حل شود']),
    (1085,'بدون رهبر',ink,['کلاینت با چند نسخه تعامل می‌کند','خواندن و نوشتن به‌صورت موازی‌اند','نصاب و ترمیم، دادهٔ کهنه را کنترل می‌کنند'])
]:
    box(x,135,470,350,white,14)
    box(x+10,145,450,60,color,12); t(x+235,175,title,27,white)
    for j,line in enumerate(lines):
        t(x+235,270+j*65,line,21,ink,False)
box(80,530,1440,70,mint,12)
t(800,565,'هدف‌های تکثیر: دسترس‌پذیری بالا • دوام داده • کار در حالت قطع ارتباط • کاهش تأخیر • مقیاس‌پذیری',22,ink,False)
save('06-17')
