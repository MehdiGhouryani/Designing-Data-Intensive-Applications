"""Chapter seven sharding diagrams."""
from cloud import start, box, label as t, arrow, white, ink, sea, mint, orange, sand
import cloud as c


def save(name):
    c.im.save(f"figures/{name}.png", optimize=True)


def card(x, y, w, h, title, color=ink, size=34):
    box(x, y, w, h, white, 18)
    box(x + 10, y + 10, w - 20, 66, color, 14)
    t(x + w // 2, y + 43, title, size, white)


# Replication and sharding: each node leads some shards and follows others.
start(700)
card(16, 15, 1568, 660, 'ترکیب بخش‌بندی و تکثیر', sea, 38)
node_x = [80, 575, 1070]
node_titles = ['گرهٔ ۱', 'گرهٔ ۲', 'گرهٔ ۳']
for x, title in zip(node_x, node_titles):
    box(x, 145, 430, 440, white, 16)
    box(x + 10, 155, 410, 58, sea, 12)
    t(x + 215, 184, title, 28, white)
rows = [
    [('بخش ۱ • رهبر', mint), ('بخش ۲ • پیرو', sand), ('بخش ۳ • پیرو', sand)],
    [('بخش ۱ • پیرو', sand), ('بخش ۲ • رهبر', mint), ('بخش ۳ • پیرو', sand)],
    [('بخش ۱ • پیرو', sand), ('بخش ۲ • پیرو', sand), ('بخش ۳ • رهبر', mint)]
]
for i, x in enumerate(node_x):
    for j, (label, color) in enumerate(rows[i]):
        y = 250 + j * 100
        box(x + 35, y, 360, 72, color, 12)
        t(x + 215, y + 36, label, 22, ink)
box(100, 610, 1400, 45, mint, 10)
t(800, 632, 'هر بخش یک رهبر دارد؛ نسخه‌های همان بخش برای تحمل خطا روی گره‌های دیگر تکثیر می‌شوند.', 21, ink, False)
save('07-00')

# Horizontal scale-up versus scale-out.
start(620)
card(16, 15, 1568, 590, 'مقیاس‌پذیری عمودی و افقی', sea, 38)
box(55, 140, 690, 400, white, 16)
box(855, 140, 690, 400, white, 16)
box(65, 150, 670, 60, sea, 12); t(400, 180, 'مقیاس‌پذیری عمودی', 28, white)
box(865, 150, 670, 60, orange, 12); t(1200, 180, 'مقیاس‌پذیری افقی', 28, white)
box(250, 270, 300, 150, mint, 18)
t(400, 315, 'یک ماشین', 30, ink)
t(400, 370, 'منابع بیشتر', 25, sea, False)
for x in [970, 1165, 1360]:
    box(x - 70, 270, 140, 100, mint, 12)
    t(x, 320, 'گره', 24, ink)
    box(x - 70, 390, 140, 45, sand, 10)
    t(x, 412, 'بخش داده', 18, ink, False)
box(105, 465, 590, 55, sand, 10); t(400, 492, 'ارتقای ماشین موجود', 22, ink)
box(905, 465, 590, 55, sand, 10); t(1200, 492, 'افزودن ماشین‌های بیشتر', 22, ink)
save('07-01')

# Multitenant isolation using separate shards and self-contained cells.
start(620)
card(16, 15, 1568, 590, 'جداسازی مستأجران در معماری مبتنی بر سلول', sea, 34)
for x, title, tenants, color in [
    (45, 'سلول A', 'مستأجر ۱ • مستأجر ۲', sea),
    (565, 'سلول B', 'مستأجر ۳ • مستأجر ۴', orange),
    (1085, 'سلول C', 'مستأجر ۵ • مستأجر ۶', ink)
]:
    box(x, 150, 470, 370, white, 16)
    box(x + 10, 160, 450, 60, color, 12); t(x + 235, 190, title, 27, white)
    box(x + 55, 260, 360, 70, mint, 12); t(x + 235, 295, tenants, 22, ink)
    box(x + 55, 360, 360, 90, sand, 12)
    t(x + 235, 395, 'سرویس + ذخیره‌سازی', 22, ink)
    t(x + 235, 425, 'مستقل از سلول‌های دیگر', 18, sea, False)
box(100, 555, 1400, 50, mint, 10)
t(800, 580, 'جداسازی منابع و خطا؛ امکان پشتیبان‌گیری، بازیابی و اعمال سیاست منطقه‌ای برای هر مستأجر', 21, ink, False)
save('07-02')

# Partition-key routing and an uneven hot shard.
start(620)
card(16, 15, 1568, 590, 'نگاشت کلید بخش‌بندی به بخش‌های داده', sea, 36)
box(70, 150, 330, 300, white, 14)
box(80, 160, 310, 58, sea, 12); t(235, 189, 'کلیدهای ورودی', 25, white)
for i, label in enumerate(['tenant-A', 'tenant-B', 'tenant-C', 'tenant-D']):
    box(115, 245 + i * 45, 240, 34, sand, 8); t(235, 262 + i * 45, label, 18, ink)
box(550, 245, 300, 110, mint, 14); t(700, 290, 'تابع تعیین بخش', 28, ink)
c.D.line((400, 300, 540, 300), sea, width=6)
c.D.polygon([(540, 300), (518, 286), (518, 314)], sea)
for x, title, color, load in [
    (1030, 'بخش ۱', mint, 'بار متعادل'),
    (1240, 'بخش ۲', mint, 'بار متعادل'),
    (1450, 'بخش داغ', orange, 'بار بسیار زیاد')
]:
    box(x - 85, 220, 170, 145, color, 12)
    t(x, 270, title, 23, ink if color == mint else white)
    t(x, 320, load, 18, ink if color == mint else white, False)
c.D.line((850, 300, 940, 300), sea, width=6)
c.D.polygon([(940, 300), (918, 286), (918, 314)], sea)
box(100, 500, 1400, 75, sand, 12)
t(800, 538, 'انتخاب کلید بخش‌بندی تعیین می‌کند داده چگونه توزیع شود؛ کلیدهای بسیار پرترافیک می‌توانند نقطهٔ داغ بسازند.', 22, ink, False)
save('07-03')


# Key-range sharding as encyclopedia volumes.
start(620)
card(16, 15, 1568, 590, 'بخش‌بندی بر اساس بازهٔ کلید', sea, 38)
t(800, 125, 'هر جلد بازه‌ای پیوسته از عنوان‌ها را در بر می‌گیرد.', 25, ink, False)
for i,(label,width) in enumerate([('A–B',150),('C–D',160),('E–G',180),('H–K',200),('L–N',190),('O–S',230),('T–Z',300)]):
    x=60+i*210
    box(x,260,min(width,205),190,mint if i<5 else sand,12)
    t(x+min(width,205)//2,315,'جلد '+str(i+1),22,ink)
    t(x+min(width,205)//2,385,label,24,sea,False)
box(80,500,1440,55,sand,10)
t(800,528,'مرزها باید با توجه به توزیع واقعی داده انتخاب شوند؛ فاصلهٔ بازه‌ها لزوماً برابر نیست.',22,ink,False)
save('07-04')

# Sensor timestamp hot spot versus sensor-prefixed keys.
start(620)
card(16,15,1568,590,'کاهش نقطهٔ داغ در داده‌های حسگر',sea,36)
box(55,140,690,390,white,14); box(855,140,690,390,white,14)
box(65,150,670,60,orange,12); t(400,180,'کلید فقط بر اساس زمان',26,white)
box(865,150,650,60,sea,12); t(1190,180,'شناسهٔ حسگر + زمان',26,white)
for i in range(4):
    box(125+i*135,260,110,65,sand,10); t(180+i*135,293,'زمان',20,ink)
c.D.line((180,335,400,390),orange,width=4)
c.D.line((315,335,400,390),orange,width=4)
c.D.line((450,335,400,390),orange,width=4)
c.D.line((585,335,400,390),orange,width=4)
box(270,390,260,75,orange,12); t(400,427,'بخش ماه جاری',23,white)
for i in range(4):
    box(905+i*145,260,120,65,mint,10); t(965+i*145,293,'حسگر '+str(i+1),19,ink)
    box(905+i*145,370,120,65,sand,10); t(965+i*145,403,'بازهٔ زمان',18,ink)
box(100,485,610,35,sand,8); t(405,502,'همهٔ نوشتن‌ها به یک بخش داغ می‌روند',17,ink)
box(900,485,560,35,mint,8); t(1180,502,'نوشتن‌ها میان حسگرها پخش می‌شوند',17,ink)
save('07-04-sensors')

# Modulo-N hashing before and after adding a node.
start(620)
card(16,15,1568,590,'چرا روش hash(key) % N بازتوازن ناکارآمدی دارد؟',sea,32)
for x,title,nodes in [(45,'پیش از افزودن گره: N = 3',3),(815,'پس از افزودن گره: N = 4',4)]:
    box(x,135,740,420,white,14)
    box(x+10,145,720,58,sea if nodes==3 else orange,12)
    t(x+370,174,title,25,white)
    for i in range(nodes):
        bx=x+35+i*(660//nodes)
        box(bx,260,660//nodes-20,70,mint if i<3 else sand,10)
        t(bx+(660//nodes-20)//2,295,'گره '+str(i),22,ink)
    t(x+370,390,'کلیدها با باقیماندهٔ تقسیم هش تخصیص می‌یابند.',21,ink,False)
box(170,475,1260,55,sand,10); t(800,502,'با تغییر N، بسیاری از کلیدها به گره‌ای دیگر منتقل می‌شوند.',22,ink,False)
save('07-05-modulo')

# Fixed number of virtual shards per physical node.
start(620)
card(16,15,1568,590,'تعداد ثابت شاردها و جابه‌جایی شاردهای کامل',sea,34)
for x,title in [(45,'۱۰ گره • ۱۰۰۰ شارد'),(815,'۱۱ گره • ۱۰۰۰ شارد')]:
    box(x,135,740,420,white,14)
    box(x+10,145,720,58,sea if x<500 else orange,12); t(x+370,174,title,26,white)
    for i in range(5):
        bx=x+45+i*130
        box(bx,270,110,95,mint if i<4 else sand,10)
        t(bx+55,305,'گره '+str(i+1),20,ink)
        t(bx+55,340,'شاردها',18,sea,False)
    t(x+370,435,'فقط مالکیت شاردها تغییر می‌کند؛ کلیدها به همان شارد می‌مانند.',20,ink,False)
box(190,485,1180,45,sand,10); t(780,507,'انتقال شاردهای کامل معمولاً از تقسیم و بازنویسی داده ارزان‌تر است.',20,ink,False)
save('07-05-fixed')

# Hash function followed by contiguous hash ranges.
start(620)
card(16,15,1568,590,'بخش‌بندی بر اساس بازه‌های هش',sea,36)
box(65,180,280,250,white,14); t(205,220,'کلیدها',27,ink)
for i,label in enumerate(['زمان ۱','زمان ۲','زمان ۳','زمان ۴']):
    box(100,260+i*38,210,30,sand,8); t(205,275+i*38,label,18,ink)
box(460,260,250,100,mint,14); t(585,310,'تابع هش',29,ink)
c.D.line((345,305,450,305),sea,width=5); c.D.polygon([(450,305),(428,291),(428,319)],sea)
box(800,260,220,100,orange,14); t(910,310,'مقدار هش',27,white)
c.D.line((710,310,790,310),sea,width=5); c.D.polygon([(790,310),(768,296),(768,324)],sea)
for i,(x,low,high) in enumerate([(1110,'0','16,383'),(1215,'16,384','32,767'),(1320,'32,768','49,151'),(1425,'49,152','65,535')]):
    box(x-40,210,110,190,mint if i%2==0 else sand,8)
    t(x+15,260,'شارد '+str(i),18,ink)
    t(x+15,330,low,15,ink,False); t(x+15,360,high,15,ink,False)
save('07-05-hashrange')

# Multiple token/hash ranges assigned to each node.
start(620)
card(16,15,1568,590,'تقسیم بازه‌های هش میان گره‌ها',sea,36)
for i,(x,title,ranges) in enumerate([
    (55,'گره ۱',['۰–۸۸','۳۰۹–۳۹۸','۹۳۰–۱۰۲۴']),
    (565,'گره ۲',['۱۲۸–۳۰۹','۳۹۸–۵۱۱','۶۷۲–۹۳۰']),
    (1075,'گره ۳',['۶۰–۱۲۸','۲۷۶–۳۰۹','۵۵۱–۶۷۲'])
]):
    box(x,150,450,350,white,14)
    box(x+10,160,430,58,sea if i<2 else orange,12); t(x+225,189,title,26,white)
    for j,rng in enumerate(ranges):
        box(x+45,250+j*65,360,48,mint if i<2 else sand,10)
        t(x+225,274+j*65,rng,22,ink)
box(100,535,1400,50,sand,10); t(800,560,'هر گره چند بازه نگه می‌دارد؛ با افزودن گره، فقط بخشی از این بازه‌ها منتقل می‌شود.',21,ink,False)
save('07-05-ranges')

# Consistent hashing minimizes key movement when a node is added.
start(620)
card(16,15,1568,590,'هش‌گذاری سازگار و جابه‌جایی حداقلی کلیدها',sea,34)
box(55,140,690,390,white,14); box(855,140,690,390,white,14)
box(65,150,670,58,sea,12); t(400,179,'پیش از افزودن گره',26,white)
box(865,150,650,58,orange,12); t(1190,179,'پس از افزودن گره',26,white)
for x,label in [(180,'گره A'),(400,'گره B'),(620,'گره C')]:
    box(x-70,275,140,75,mint,10); t(x,312,label,22,ink)
for i,(x,label) in enumerate([(950,'گره A'),(1110,'گره B'),(1270,'گره C'),(1430,'گره D')]):
    box(x-65,275,130,75,orange if i==3 else mint,10); t(x,312,label,21,white if i==3 else ink)
box(125,400,550,75,sand,10); t(400,438,'بیشتر کلیدها در جای خود می‌مانند',22,ink)
box(925,400,550,75,sand,10); t(1200,438,'فقط بخشی از کلیدها به گرهٔ D می‌روند',22,ink)
save('07-05-consistent')


# Hot-key mitigation: dedicated shard or application-level key splitting.
start(620)
card(16,15,1568,590,'دو راهبرد برای مدیریت کلید داغ',sea,36)
box(55,140,690,390,white,14); box(855,140,690,390,white,14)
box(65,150,670,60,sea,12); t(400,180,'شارد اختصاصی',27,white)
box(865,150,650,60,orange,12); t(1190,180,'تقسیم کلید در برنامه',27,white)
box(230,270,320,90,mint,14); t(390,315,'کلید داغ',28,ink)
box(270,400,240,65,orange,12); t(390,432,'ماشین اختصاصی',22,white)
c.D.line((390,360,390,390),sea,width=5)
for i in range(4):
    x=920+i*140
    box(x,265,120,70,mint,10); t(x+60,300,'کلید '+str(i+1),20,ink)
    c.D.line((1190,230,x+60,255),orange,width=3)
box(930,390,500,70,sand,12); t(1180,425,'خواندن: ترکیب نتیجهٔ همهٔ کلیدها',21,ink)
box(105,485,590,28,sand,8); t(400,499,'توزیع ساده، اما نیازمند ظرفیت جداگانه',17,ink)
box(900,485,580,28,sand,8); t(1190,499,'نوشتن پخش می‌شود؛ خواندن پرهزینه‌تر است',17,ink)
save('07-06')

# Automatic rebalancing risks and human-in-the-loop control.
start(620)
card(16,15,1568,590,'متعادل‌سازی خودکار و خطر خرابی زنجیره‌ای',sea,34)
box(55,140,690,390,white,14); box(855,140,690,390,white,14)
box(65,150,670,58,orange,12); t(400,179,'خودکارسازی بدون کنترل',25,white)
box(865,150,670,58,sea,12); t(1200,179,'تأیید انسانی',25,white)
for i,(label,y) in enumerate([('گره کند می‌شود',250),('خرابی اشتباه تشخیص داده می‌شود',325),('بار به گره‌های دیگر منتقل می‌شود',400)]):
    box(130,y,540,55,sand if i<2 else orange,10); t(400,y+27,label,21,ink if i<2 else white)
    if i<2:
        c.D.line((400,y+55,400,y+68),orange,width=4)
        c.D.polygon([(400,y+68),(390,y+55),(410,y+55)],orange)
box(950,250,500,70,mint,12); t(1200,285,'سامانه وضعیت را گزارش می‌کند',23,ink)
box(950,365,500,70,sand,12); t(1200,400,'مدیر بررسی و تأیید می‌کند',23,ink)
c.D.line((1200,320,1200,355),sea,width=4)
box(100,485,1400,40,mint,10); t(800,505,'کنترل انسانی کندتر است، اما از تصمیم‌های شتاب‌زده و فشار آبشاری جلوگیری می‌کند.',20,ink,False)
save('07-07')

# Three request-routing patterns for sharded databases.
start(650)
card(16,15,1568,620,'سه الگوی مسیریابی درخواست',sea,36)
for x,title in [(45,'۱. تماس با هر گره'),(565,'۲. لایهٔ مسیریابی'),(1085,'۳. کلاینت آگاه از شارد')]:
    box(x,140,470,450,white,14)
    box(x+10,150,450,60,sea,12); t(x+235,180,title,24,white)
box(95,270,130,65,sand,10); t(160,302,'کلاینت',20,ink)
box(280,260,150,75,mint,10); t(355,297,'گره تصادفی',20,ink)
box(280,405,150,75,orange,10); t(355,442,'مالک شارد',20,white)
c.D.line((225,300,270,300),sea,width=4); c.D.line((355,335,355,395),orange,width=4)
box(615,270,130,65,sand,10); t(680,302,'کلاینت',20,ink)
box(800,260,150,75,mint,10); t(875,297,'لایهٔ مسیریابی',18,ink)
box(800,405,150,75,orange,10); t(875,442,'گرهٔ مالک',20,white)
c.D.line((745,300,790,300),sea,width=4); c.D.line((875,335,875,395),orange,width=4)
box(1125,270,130,65,sand,10); t(1190,302,'کلاینت',20,ink)
box(1330,345,150,75,orange,10); t(1405,382,'گرهٔ مالک',20,white)
c.D.line((1255,305,1320,365),sea,width=4)
save('07-08')

# Coordination service stores authoritative shard ownership and notifies routers.
start(620)
card(16,15,1568,590,'هماهنگی و نگهداری نگاشت شاردها به گره‌ها',sea,34)
box(570,135,460,100,orange,14); t(800,185,'ZooKeeper / etcd',29,white)
box(80,330,330,90,mint,12); t(245,375,'گره‌های پایگاه داده',24,ink)
box(620,330,360,90,sand,12); t(800,375,'لایهٔ مسیریابی',25,ink)
box(1170,330,330,90,mint,12); t(1335,375,'کلاینت آگاه از شارد',23,ink)
c.D.line((800,235,245,320),sea,width=4)
c.D.line((800,235,800,320),sea,width=4)
c.D.line((800,235,1335,320),sea,width=4)
box(120,485,1360,65,sand,10); t(800,518,'تغییر مالکیت یا عضویت گره‌ها به مشترکان وضعیت اعلام می‌شود.',22,ink,False)
save('07-08-coordination')


# Local secondary indexes: each shard indexes only its own records.
start(650)
card(16,15,1568,620,'نمایهٔ ثانویهٔ محلی',sea,36)
for x,title,ids in [
    (90,'شارد ۰','شناسه‌ها: 191، 214، 306'),
    (870,'شارد ۱','شناسه‌ها: 515، 768، 893')
]:
    box(x,155,600,310,white,14)
    box(x+10,165,580,58,sea,12); t(x+300,194,title,27,white)
    box(x+45,265,510,75,mint,10); t(x+300,302,ids,21,ink)
    box(x+45,365,510,65,sand,10); t(x+300,397,'نمایهٔ محلی رنگ و سازنده',21,ink)
box(280,520,1040,65,orange,12); t(800,552,'جست‌وجوی همهٔ خودروهای قرمز: پرس‌وجو از همهٔ شاردها و ادغام پاسخ‌ها',23,white)
c.D.line((390,465,500,510),sea,width=4)
c.D.line((1170,465,1060,510),sea,width=4)
save('07-10')

# Global secondary index: index terms are sharded independently of primary records.
start(650)
card(16,15,1568,620,'نمایهٔ ثانویهٔ سراسری',sea,36)
box(55,140,650,390,white,14); box(855,140,650,390,white,14)
box(65,150,630,58,sea,12); t(380,179,'شاردهای دادهٔ اصلی',27,white)
box(865,150,630,58,orange,12); t(1180,179,'شاردهای نمایهٔ سراسری',27,white)
for i,(x,label) in enumerate([(130,'شارد ۰'),(350,'شارد ۱'),(570,'شارد ۲')]):
    box(x,260,170,95,mint,10); t(x+85,307,label,22,ink)
for i,(x,label) in enumerate([(930,'رنگ A–R'),(1160,'رنگ S–Z')]):
    box(x,260,190,95,sand,10); t(x+95,307,label,22,ink)
c.D.line((1025,355,220,450),sea,width=4)
c.D.line((1025,355,440,450),sea,width=4)
c.D.line((1025,355,660,450),sea,width=4)
box(180,455,420,55,mint,10); t(390,482,'شناسه‌های خودروهای قرمز',21,ink)
box(990,455,390,55,orange,10); t(1185,482,'color:red → postings list',21,white)
c.D.line((990,482,610,482),orange,width=4)
save('07-11')

# Chapter summary: sharding strategies and secondary-index placement.
start(650)
card(16,15,1568,620,'جمع‌بندی فصل هفتم: بخش‌بندی و نمایه‌ها',sea,36)
for x,title,color,items in [
    (45,'بخش‌بندی بر اساس بازه',sea,['کلیدها مرتب می‌مانند','پرس‌وجوی بازه‌ای سریع است','خطر نقطهٔ داغ']),
    (565,'بخش‌بندی بر اساس هش',orange,['بار یکنواخت‌تر توزیع می‌شود','ترتیب کلیدها از بین می‌رود','متعادل‌سازی با شاردهای مجازی']),
    (1085,'نمایه‌های ثانویه',ink,['محلی: نوشتن ساده‌تر','سراسری: خواندن هدفمندتر','تراکنش چندشاردی پیچیده‌تر'])
]:
    box(x,145,470,350,white,14)
    box(x+10,155,450,58,color,12); t(x+235,184,title,25,white)
    for i,item in enumerate(items):
        t(x+235,285+i*65,item,22,ink,False)
box(100,535,1400,55,mint,10)
t(800,562,'هدف اصلی: توزیع یکنواخت داده و بار، با حداقل هزینهٔ مسیریابی و هماهنگی.',22,ink,False)
save('07-12')


# Overview: partition keys are hashed before being assigned to hash ranges.
start(620)
card(16,15,1568,590,'نمای کلی بخش‌بندی بر اساس هش',sea,36)
box(65,190,280,240,white,14); t(205,225,'کلیدهای بخش‌بندی',24,ink)
for i,label in enumerate(['کاربر ۱','کاربر ۲','حسگر ۱','سفارش ۴']):
    box(105,265+i*36,200,28,sand,8); t(205,279+i*36,label,18,ink)
box(465,260,250,100,mint,14); t(590,310,'تابع هش',29,ink)
c.D.line((345,310,455,310),sea,width=5); c.D.polygon([(455,310),(433,296),(433,324)],sea)
box(825,260,220,100,orange,14); t(935,310,'مقدار هش',27,white)
c.D.line((715,310,815,310),sea,width=5); c.D.polygon([(815,310),(793,296),(793,324)],sea)
for i,(x,low,high) in enumerate([(1120,'۰–۱۶۳۸۳',''),(1225,'۱۶۳۸۴–۳۲۷۶۷',''),(1330,'۳۲۷۶۸–۴۹۱۵۱',''),(1435,'۴۹۱۵۲–۶۵۵۳۵','')]):
    box(x-50,235,100,150,mint if i%2==0 else sand,8)
    t(x,285,'شارد '+str(i),17,ink)
    t(x,335,low,14,ink,False)
box(120,485,1360,55,sand,10)
t(800,512,'هش‌گذاری ترتیب کلیدها را از بین می‌برد، اما می‌تواند توزیع بار را یکنواخت‌تر کند.',22,ink,False)
save('07-05')

# Compare local and global secondary-index partitioning.
start(620)
card(16,15,1568,590,'دو روش بخش‌بندی نمایهٔ ثانویه',sea,36)
box(55,140,690,400,white,14); box(855,140,690,400,white,14)
box(65,150,670,58,sea,12); t(400,179,'نمایهٔ محلی',26,white)
box(865,150,670,58,orange,12); t(1200,179,'نمایهٔ سراسری',26,white)
for x in [145,390,635]:
    box(x-80,260,160,75,mint,10); t(x,297,'شارد داده',22,ink)
    box(x-80,370,160,65,sand,10); t(x,402,'نمایهٔ خودش',20,ink)
for x in [950,1210,1450]:
    box(x-85,260,170,75,mint,10); t(x,297,'شارد اصلی',21,ink)
box(1030,390,340,65,orange,10); t(1200,422,'نمایهٔ جداگانه',23,white)
c.D.line((1200,335,1200,380),orange,width=4)
box(90,485,620,35,sand,8); t(400,502,'خواندن: معمولاً جست‌وجو در همهٔ شاردها',18,ink)
box(890,485,620,35,sand,8); t(1200,502,'نوشتن: ممکن است چند شارد نمایه تغییر کند',18,ink)
save('07-09')
