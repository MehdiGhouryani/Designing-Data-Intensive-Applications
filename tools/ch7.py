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
