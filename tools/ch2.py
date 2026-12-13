"""Chapter 2 illustrations. The row values and recipient lists follow figures 2-1 and 2-2."""
from cloud import start, box, label as t, arrow, white, ink, sea, mint, orange, sand
import cloud as c

def save(i):
    c.im.save(f'figures/02-{i:02d}.png',optimize=True)

start(415)
for x,h,detail,accent in [(399,'چه کاری انجام شود؟','نمایش تازه‌ترین پست‌ها',ink),(1201,'با چه شرطی؟','حداکثر پنج ثانیه پس از انتشار',sea)]:
    box(x-372,28,744,358,white)
    box(x-353,44,706,101,accent)
    t(x,93,h,41,white)
    t(x,223,detail,40)
    t(x,322,'نیاز کارکردی' if x<800 else 'نیاز غیرکارکردی',37,accent)
save(0)

start(484)
t(800,72,'تعداد پست در یک ثانیه',46)
for y,n,s in [(170,5800,'میانگین   ۵٬۸۰۰'),(297,150000,'اوج   ۱۵۰٬۰۰۰')]:
    box(62,y,1000,68,'#DDE6EB',8)
    box(62,y,round(n/150),68,sea if n<6000 else orange,7)
    t(1325,y+32,s,42)
t(800,422,'نرخ اوج تقریباً ۲۶ برابر میانگین است.',37,sea)
save(1)

start(800)
def row(y,name,cols,values,keys):
    t(171,y,name,43,ink)
    x=327
    for (col,w),v in zip(cols,values):
        box(x,y-90,w-5,78,ink,8)
        box(x,y-8,w-5,96,mint if col in keys else white,8)
        t(x+w//2,y-50,col,32,white)
        t(x+w//2,y+40,v,33,sea if col in keys else ink,False)
        x+=w
row(131,'follows',[('follower_id',560),('followee_id',660)],['17055506','12'],['followee_id'])
row(395,'posts',[('id',108),('sender_id',246),('text',556),('timestamp',310)],['20','12','just setting up my twttr','1142974214'],['sender_id'])
row(659,'users',[('id',462),('screen_name',352),('profile_image',406)],['12','jack','1234567.jpg'],['id'])
for x,y in [(1217,220),(558,484)]:
    c.D.line((x,y,x,y+39,558,y+39,558,y+73),sea,7)
    c.D.polygon([(544,y+63),(572,y+63),(558,y+84)],sea)
t(151,185,'کاربر فعلی',30,sea)
arrow(250,324,171)
save(2)

start(650)
def posts(x,y,items):
    for i,n in enumerate(items):
        box(x+i*67,y-40,62,80,orange if n==8 else ink,10)
        t(x+i*67+31,y,'T'+str(n),32,white)
t(321,151,'انتشار پست تازه',41,orange)
t(321,241,'همهٔ پست‌ها',36)
posts(60,326,range(8,0,-1))
t(682,180,'توزیع',35,sea)
t(1402,53,'درخواست خواندن',31,ink)
t(1402,98,'Web / API',30,ink)
for i,(y,v) in enumerate([(150,[7,5,3,1]),(346,[8,6,5]),(542,[8,7,5,4,3])]):
    t(1072,y-91,'گیرندهٔ '+ '۱۲۳'[i],36,sea)
    posts(914,y,v)
    c.D.line((594,326,671,326,822,y),sea,6)
    arrow(820,904,y,sea)
    end=924+67*len(v)
    c.D.line((1490,y,end,y),ink,5)
    c.D.polygon([(end,y),(end+23,y-13),(end+23,y+13)],ink)
    c.D.ellipse((1474,y-15,1505,y+15),ink)
save(3)

# Figure 2-3 is a schematic, not measured performance.
def line(points, color=ink, width=5):
    c.D.line(points,color,width)
def dashed(x,y,end,color):
    for i in range(x,end,23): line((i,y,min(end,i+12),y),color,4)

start(640)
box(284,25,1278,520,white)
arrow(316,1520,511,ink)
line((316,511,316,62))
c.D.polygon([(316,42),(303,68),(329,68)],ink)
t(148,80,'زمان پاسخ',37)
t(148,367,'زمان خدمت‌دهی',29)
t(148,423,'بدون بار',32)
dashed(264,393,1100,sea)
for y in range(55,505,24):line((1320,y,1320,y+13),orange,5)
curve=[(318,393),(422,393),(534,392),(650,387),(770,376),(870,362),(960,345),(1040,323),(1100,300),(1160,270),(1210,236),(1250,196),(1276,148),(1290,102),(1293,61)]
line(curve,sea,10)
t(1290,583,'سقف توان سخت‌افزار',36,orange)
t(629,583,'توان عملیاتی',39)
save(4)

start(677)
def diag(x,y,u,v):
    line((x,y,u,v),sea,11)
    sign=1 if v>y else -1
    c.D.polygon([(u,v),(u-40,v-8*sign),(u-11,v-39*sign)],sea)
t(121,151,'کلاینت',36)
t(121,357,'سرویس',36)
t(304,60,'ارسال درخواست',32)
t(1290,60,'دریافت پاسخ',32)
t(1514,101,'زمان',29)
for y in [151,357]:arrow(220,1560,y,ink)
for x,y in [(260,151),(515,357),(757,357),(1104,357),(1150,357),(1390,151)]:
    for v in range(y,550,17):line((x,v,x,v+8),'#73939F',3)
diag(260,151,515,357)
diag(1150,357,1390,151)
t(490,226,'درخواست',30,sea)
t(1180,226,'پاسخ',30,sea)
box(515,328,242,59,sand,4)
box(757,328,347,59,mint,4)
box(1104,328,46,59,sand,4)
t(931,358,'پردازش',31)
for x,l in [(387,'تأخیر شبکه'),(636,'صف ورودی'),(930,'زمان خدمت‌دهی'),(1280,'تأخیر شبکه')]:t(x,488,l,31)
line((1126,388,1126,418,1037,418),orange,3)
t(969,420,'صف خروجی',25,orange)
line((260,544,1390,544),ink,4)
for x in (260,515,757,1104,1150,1390):line((x,532,x,556),ink,5)
t(825,610,'زمان پاسخ از دید کلاینت',37,sea)
save(5)

# Relative bar heights and guide positions digitized from the original image.
# Neither the source nor this rendering specifies a numerical time scale.
heights=[84,380,145,161,232,110,329,248,122,107,172,178,99,111,111,278,53,222,340,84,156,205,115,253,66,198,111,113,147,171,126,207,469,101,94,297,100,146,155,76,253,98,216,212,146,273,133,135,172,115,108,223,120,120,128,169,210,604,136,98,56,305,170,178,178,104,204,122,198,326,146,198,166,139,249,73,123,58,398,360,175,106,93,237,332,107,118,215,139,283,120,358,206,111,143,72,142,419,108,380]
assert len(heights)==100
start(661)
box(240,25,1330,590,white)
t(395,64,'زمان پاسخ',34)
for i,h in enumerate(heights):
    c.D.rectangle((285+i*12,552-round(h*.70),293+i*12,552),'#98A5B2')
for h,l,dy,col in [(607,'صدک ۹۹',0,orange),(383,'صدک ۹۵',0,orange),(181,'میانگین',-25,ink),(149,'میانه',24,sea)]:
    y=552-round(h*.70)
    t(111,y+dy,l,32,col)
    line((195,y+dy,255,y),col,3)
    if l=='میانگین':line((255,y,1510,y),col,4)
    else:dashed(255,y,1510,col)
arrow(261,1543,553,ink)
line((261,553,261,65),ink,4)
c.D.polygon([(261,45),(249,71),(273,71)],ink)
t(902,606,'۱۰۰ درخواست به ترتیب نمونه',34)
save(6)

start(915)
t(786,53,'مدت فراخوانی‌های موازی به میلی‌ثانیه',38)
box(30,111,1540,730,white)
t(648,167,'درخواست کاربر',33)
line((255,204,1040,204),ink,18)
for i,ms in enumerate([92,76,103,143,86,487,133]):
    y=260+76*i
    x=255+round(ms*785/487)
    col=orange if ms==487 else sea
    t(126,y,'Backend '+str(i+1),26,col)
    box(255,y-17,x-255,34,col,6)
    t(x+58,y,str(ms),29,col)
    line((1327,504,1400,y),col,3)
    c.D.ellipse((1390,y-10,1410,y+10),col)
    t(1445,y,'B'+str(i+1),24,col)
    line((1474,y,1501,y),col,3)
    box(1502,y-18,45,34,col,4)
    c.D.ellipse((1502,y+9,1547,y+24),col)
    c.D.ellipse((1502,y-24,1547,y-8),col,outline=white,width=2)
line((255,205,255,743),ink,3)
line((1040,205,1040,640),orange,3)
box(1165,417,163,172,ink)
t(1247,476,'برنامهٔ',30,white)
t(1247,541,'وب',31,white)
t(800,795,'فراخوانی ششم، پایان درخواست را به تأخیر می‌اندازد.',35,orange)
save(7)

# Translator diagrams. All coordinates refer to a 1600-pixel canvas.
def tag(x,y,w,s,bg=ink,fg=white,z=35):
    box(x-w//2,y-46,w,92,bg,18)
    t(x,y,s,z,fg)

def link(x,y,u,v,col=ink):
    c.D.line((x,y,u,v),col,7)

start(442)
for y,copy in [(115,False),(327,True)]:
    tag(221,y,384,'دو دیسک' if copy else 'یک دیسک')
    c.disk(568,y,orange)
    link(533,y-40,603,y+30,white)
    link(603,y-40,533,y+30,white)
    if copy:
        c.disk(814,y,sea)
    arrow(923,1068,y)
    tag(1320,y,464,'خواندن از نسخهٔ سالم' if copy else 'توقف خواندن',sea if copy else orange)
save(8)

start(428)
for j,s in enumerate(['گیرندهٔ اول','گیرندهٔ دوم','گیرندهٔ سوم']):
    x=276+524*j
    tag(x,78,472,s)
    for i in range(2):
        ok=(j==2)==bool(i)
        tag(x,207+i*125,470,('ماشین دوم' if i else 'ماشین اول') if ok else ('در انتظار' if not i else 'بدون ارسال دوباره'),mint if ok else white,sea if ok else ink)
save(9)

start(540)
for i in range(3):
    x=275+525*i
    tag(x,77,465,['مرحلهٔ اول','مرحلهٔ دوم','مرحلهٔ سوم'][i])
    for j in range(3):
        y=208+j*122
        box(x-230,y-48,460,96,sand if i==j else mint)
        t(x-160,y,'ABC'[j],38)
        t(x+37,y,'راه‌اندازی مجدد' if i==j else 'در حال خدمت',34,orange if i==j else sea)
save(10)

start(396)
for j,(title,a,b) in enumerate([('تشخیص','اولین نشانهٔ مشکل','چه بود؟'),('بازیابی','چه چیزی بازگشت را','کند کرد؟'),('پیشگیری','چه تغییری مانع','تکرار حادثه می‌شود؟')]):
    x=265+535*j
    box(x-230,32,460,332,white)
    tag(x,83,460,title,[ink,orange,sea][j])
    t(x,216,a,36)
    t(x,294,b,36)
    if j<2: arrow(x+236,x+300,202)
save(11)

start(460)
for x,title in [(660,'کاربران هم‌زمان'),(1280,'حجم دادهٔ هر کاربر')]:
    t(x,64,title,38)
    for i in range(2):
        y=161+i*164
        many=(x==660)==(i==0)
        for j in range(10):
            box(x-255+j*52,y-28,41,56,sea if many or j==0 else '#DCE5EA',8)
        t(x,y+66,'ده برابر' if many else 'ثابت',30,sea if many else ink)
tag(182,161,307,'حالت اول')
tag(182,325,307,'حالت دوم')
save(12)

start(380)
tag(230,190,395,'دو برابر شدن بار')
for y,a,b in [(94,'منابع ثابت','کارایی چقدر است؟'),(286,'کارایی ثابت','چقدر منابع لازم است؟')]:
    link(428,190,502,190)
    link(502,190,502,y)
    arrow(502,589,y,ink)
    tag(790,y,380,a,mint,sea)
    arrow(995,1080,y)
    tag(1322,y,460,b,sea)
save(13)

start(612)
for k,h in enumerate(['حافظهٔ مشترک','دیسک مشترک','بدون اشتراک']):
    x=273+k*527
    box(x-248,16,496,580,white)
    tag(x,78,458,h)
    for d in [-113,113]:
        u=x+d
        r=u if k else x
        v=u if k==2 else x
        link(u,201,r,350)
        link(r,350,v,495,sea)
        tag(u,206,202,'CPU',mint,sea)
    for u in ([x] if not k else [x-113,x+113]):
        tag(u,349,202,'RAM',sand,orange)
    for u in ([x] if k<2 else [x-113,x+113]):
        c.disk(u,507,sea)
save(14)

start(455)
for i,(a,b) in enumerate([('۶ میلیون درخواست','6,000,000 x 1 kB'),('۳ درخواست','3 x 2 GB')]):
    y=120+i*215
    t(344,y-50,a,37)
    t(344,y+33,b,37,sea)
    n=36 if not i else 3
    for j in range(n):
        box(669+j*540//n,y-46,540//n-4,92,ink if not i else sea,3)
    t(1395,y,'6 GB',44)
save(15)

start(427)
for i,(a,b) in enumerate([('تیم عملیات','چطور سرویس را سر پا نگه داریم؟'),('مهندس تازه‌وارد','این طراحی چطور کار می‌کند؟'),('توسعه‌دهنده','چطور قابلیت تازه‌ای اضافه کنیم؟')]):
    y=77+i*136
    tag(292,y,516,a,[sea,ink,orange][i])
    tag(1080,y,965,b,white,ink,38)
save(16)

start(403)
tag(225,200,396,'هشدار پایش')
for y,a,b,col in [(100,'مشکل شناخته‌شده','بازیابی خودکار',sea),(300,'وضعیت استثنایی','بررسی تیم عملیات',orange)]:
    link(423,200,548,y,col)
    tag(783,y,463,a,white,col)
    arrow(1030,1100,y,col)
    tag(1336,y,449,b,col)
save(17)

start(432)
tag(800,81,1510,'SELECT name FROM users WHERE id = 42;')
for i,s in enumerate(['دسترسی به دیسک','ساختارهای حافظه','درخواست‌های هم‌زمان']):
    x=285+i*515
    link(x,128,x,275,sea)
    tag(x,314,486,s,mint,sea)
tag(800,212,1510,'پایگاه داده',sea)
save(18)

start(475)
for i in range(2):
    y=88+i*230
    tag(263,y,439,'پایگاه قبلی')
    arrow(484,1118,y,ink)
    tag(1341,y,440,'پایگاه جدید',sea)
    col=orange if i else sea
    link(1341,y+46,1341,y+115,col)
    link(1341,y+115,263,y+115,col)
    if not i:
        c.D.polygon([(263,y+49),(244,y+80),(282,y+80)],col)
        link(263,y+74,263,y+115,col)
    else:
        link(243,y+93,283,y+135,col)
        link(243,y+135,283,y+93,col)
    tag(800,y+115,545,'برگشت ممکن نیست' if i else 'امکان بازگشت',c.paper,col)
save(19)

start(540)
for i,(a,b) in enumerate([('کارایی','پست چقدر زود دیده می‌شود؟'),('قابلیت اطمینان','اگر یک گره از کار بیفتد چه می‌شود؟'),('مقیاس‌پذیری','اگر بار ده برابر شود چه می‌شود؟'),('نگهداشت‌پذیری','تغییر جریان پست‌ها چقدر آسان است؟')]):
    x,y=405+i%2*790,133+i//2*270
    box(x-381,y-115,762,230,white)
    tag(x,y-58,737,a,[ink,sea,sea,ink][i])
    t(x,y+53,b,35)
save(20)
