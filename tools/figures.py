"""Rebuild all Persian diagrams. Importing cloud renders figures 5 through 8."""
import cloud as c
from cloud import label as t, start, finish, box, disk, cpu, ink, mint, sea, orange, sand, white
blue='#DDEAF9'
grey='#587189'
def line(points,color=grey,width=5):
    c.D.line(points,color,width)
def dot(x,y,color=sea,r=13):
    c.D.ellipse((x-r,y-r,x+r,y+r),color)
def arr(x,y,X,Y,col=sea):
    line((x,y,X,Y),col,6)
    u,v=(0,1) if X==x else (1 if X>x else -1,0)
    c.D.polygon([(X,Y),(X-22*u-13*v,Y-22*v+13*u),(X-22*u+13*v,Y-22*v-13*u)],col)
def tag(x,y,w,s,bg=ink,fg=white,z=36):
    box(x-w//2,y-43,w,86,bg,18)
    t(x,y,s,z,fg)
def save(name):
    c.im.save('figures/'+name+'.png',optimize=True)
def split(left,right):
    for x,h in [(400,left),(1200,right)]:
        box(x-380,20,760,500,white)
        tag(x,80,710,h,ink if x==400 else sea)

start(480)
box(25,25,1550,430,white)
for x in range(95,1540,65):
    for y in range(80,430,65): dot(x,y,'#D7E2EC',3)
c.D.ellipse((90,54,793,430),'#E1F6F1')
line((292,180,510,284),sea)
for x,y,l,col in [(292,180,'چطور کالا را پس بدهم؟',ink),(510,284,'شرایط مرجوعی',sea),(1240,330,'زمان ارسال سفارش',orange)]:
    dot(x,y,col,19)
    t(x,y-60,l,34,col)
t(1240,95,'فاصلهٔ معنایی بیشتر',35,grey)
save('preface-02')

start(578)
for x,h in [(220,'کاربر'),(800,'سرویس پاسخ‌گو'),(1380,'پایگاه داده')]:
    tag(x,70,390,h)
    line((x,117,x,507),'#BED1DA',4)
for y,h,a,b in [(155,'سرویس اول','افزودن کالا','ذخیرهٔ سبد'),(385,'سرویس دوم','مشاهدهٔ سبد','خواندن سبد')]:
    tag(800,y+55,270,h,mint,sea,32)
    for x,X,l in [(220,650,a),(950,1380,b)]:
        arr(x,y+28,X,y+28)
        t((x+X)//2,y-10,l,30)
        arr(X,y+110,x,y+110,grey)
    t(442,y+140,'تأیید ثبت' if y<200 else 'محتوای سبد',28,grey)
finish(0)

start(560)
split('پشتیبانی، وضعیت سفارش','تحلیل، تعداد سفارش‌ها')
for i,(n,status) in enumerate([('۴۱','تحویل شد'),('۴۲','در حال ارسال'),('۴۳','ثبت شد')]):
    y=205+i*111
    box(65,y-40,670,80,mint if i==1 else blue)
    t(609,y,'سفارش '+n,33)
    t(260,y,status,33,sea if i==1 else ink)
for i,(day,h,v) in enumerate([('شنبه',100,'۱۰'),('یکشنبه',180,'۱۸'),('دوشنبه',150,'۱۵'),('سه‌شنبه',220,'۲۲')]):
    x=955+i*165
    box(x-47,411-h,94,h,sea if i==3 else mint,9)
    t(x,376-h,v,32)
    t(x,459,day,31)
finish(1)

start(500)
for i in range(2):
    y=20+240*i
    box(20,y,1560,220,white)
    tag(184,y+110,275,['OLTP','OLAP'][i])
    for row in range(4):
        for k in range(6):
            box(406+k*65,y+25+row*44,58,38,(sea if row==1 else '#E3EBF3') if not i else [sea,ink,sea,ink][row],5)
    arr(830,y+110,965,y+110)
    t(1250,y+73,['یک فروش با کلید ۴۲','مجموع فروش ژانویه'][i],38)
    t(1250,y+153,['بازیابی یک رکورد','به تفکیک فروشگاه'][i],33,sea)
finish(2)

start(862)
for x,h,a,b in [(280,'مشتری','فروشگاه اینترنتی','فروش'),(800,'انباردار','مدیریت موجودی','موجودی'),(1320,'رانندهٔ کامیون','مسیریاب خودرو','داده‌های جغرافیایی')]:
    box(x-238,15,476,420,white)
    t(x,60,h,35)
    arr(x,98,x,149)
    tag(x,195,430,a)
    disk(x,325,sea)
    t(x,408,b,32)
    arr(x,440,x,535)
    t(x+102,480,'استخراج',29)
    tag(x,585,365,'تبدیل',mint,sea)
    line((x,630,x,676,800,676),sea)
arr(800,676,800,726)
t(934,706,'بارگذاری',31,sea)
tag(800,783,446,'انبار داده')
tag(260,783,414,'تحلیلگر کسب‌وکار',sand,orange,33)
arr(472,783,570,783)
t(500,738,'پرس‌وجو',27)
finish(3)

def branches(root,items):
    start(165*len(items)+76)
    y=38+len(items)*82
    disk(213,y-42,ink)
    t(213,y+77,root,34)
    line((295,y-42,470,y-42),sea)
    line((470,116,470,116+165*(len(items)-1)),sea)
    for i,(a,b) in enumerate(items):
        yy=116+165*i
        arr(470,yy,605,yy)
        tag(832,yy,430,a,mint,sea,32)
        arr(1059,yy,1129,yy)
        tag(1342,yy,404,b,ink,white,31)
branches('دریاچهٔ داده',[('انبار داده','گزارش فروش'),('آموزش مدل','پیشنهاد به کاربر')])
save('lake')
branches('دادهٔ مرجع',[('حافظهٔ موقت','خواندن سریع'),('نمایهٔ جست‌وجو','یافتن رکورد'),('نمای ذخیره‌شده','نتیجهٔ آماده')])
finish(4)

start(495)
for i,(h,u) in enumerate([('مخزن اشیا','دیسک‌های متعدد'),('تحلیل داده','پردازنده و حافظه'),('آموزش شبکهٔ عصبی','پردازندهٔ گرافیکی')]):
    x=280+i*520
    box(x-246,24,492,445,white)
    tag(x,88,450,h,ink,white,33)
    if i==0:
        for j in [-1,0,1]:disk(x+j*144,257,sea)
    elif i==1:
        cpu(x-95,254,sea)
        for j in range(4):box(x+8,188+j*38,155,30,ink,6)
    else:
        box(x-180,161,360,187,ink)
        for j in range(8):
            for k in range(4):box(x-157+j*40,179+39*k,34,32,mint,5)
    t(x,405,u,33)
finish(9)

start(615)
split('الف، درخواست نرسید','ب، پاسخ نرسید')
for dx in [0,800]:
    for x,h in [(157,'کلاینت'),(635,'سرور')]:
        t(dx+x,181,h,33)
        line((dx+x,220,dx+x,470),grey)
    arr(dx+157,291,dx+(635 if dx else 378),291)
    t(dx+385,246,'درخواست',31,sea)
    if dx:
        arr(dx+635,413,dx+424,413,orange)
        t(dx+490,364,'پاسخ',31,orange)
        tag(dx+624,340,179,'اجرا شد',mint,sea,27)
    else:t(505,359,'اجرا نشد',31)
    y=413 if dx else 291
    for j in [-1,1]:line((dx+380,y-20*j,dx+420,y+20*j),orange,10)
    dot(dx+157,470,orange)
    t(dx+339,466,'پایان مهلت',31,orange)
t(800,565,'مشاهدهٔ کلاینت در هر دو حالت یکسان است.',36)
finish(10)

start(510)
for i,h in enumerate(['برنامهٔ کاربر','سرویس سفارش','سرویس موجودی']):
    x=220+575*i
    tag(x,120,398,h,sea if i==1 else ink)
    if i<2:
        arr(x+205,120,x+370,120)
        t(x+288,49,'درخواست',30)
    if i:
        arr(x,167,x,270)
        disk(x,335,sea)
        t(x,448,'داده‌های '+['','سفارش','موجودی'][i],33)
tag(380,288,612,'نقش سرویس سفارش',blue,ink)
t(380,385,'در تماس اول سرور است',33)
t(380,445,'در تماس دوم کلاینت است',33)
finish(11)

start(497)
for y,h in [(163,'اجرای اول'),(344,'پس از تعمیر')]:
    t(166,y,h,34)
    box(328,y-43,1208,86,white)
    tag(940,y,400,'محاسبه',sand,orange)
tag(525,163,380,'کار ذخیره‌شده',ink)
tag(1345,344,380,'ادامهٔ اجرا',sea)
line((730,76,730,403),sea,6)
t(730,42,'نقطهٔ بازیابی',33,sea)
t(1183,98,'خرابی',32,orange)
dot(1146,163,orange,17)
arr(1146,245,730,245,orange)
t(940,451,'بخش نارنجی دوباره اجرا می‌شود',34,orange)
finish(12)
branches('دادهٔ اولیه',[('دفتر ثبت','حذف چگونه است؟'),('دادهٔ آموزشی','اثر بر مدل چیست؟')])
finish(13)
start(584)
for i,(h,u) in enumerate([('بار کاری','تراکنش یا تحلیل؟'),('بهره‌برداری','چه کسی سرویس را اداره می‌کند؟'),('توزیع','یک ماشین کافی است؟'),('حقوق کاربران','چه داده‌ای را باید نگه داشت؟')]):
    x=405+i%2*790
    y=150+i//2*285
    box(x-375,y-126,750,252,white)
    dot(x+282,y-55,sea,40)
    t(x+282,y-55,'۱۲۳۴'[i],32,white)
    t(x,y-53,h,36,sea)
    t(x,y+51,u,36)
finish(14)
