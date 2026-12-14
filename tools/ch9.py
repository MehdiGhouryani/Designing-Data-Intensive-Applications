"""Rebuild the translator's diagrams for chapter nine."""
import cloud as c
from cloud import box, label as t, sea, orange, ink, white, mint, sand


def begin(title, height=680):
    c.start(height)
    box(25, 22, 1550, 100, ink)
    t(800, 69, title, 46, white)


def save(index):
    c.im.save(f'figures/09-{index:02}.png', optimize=True)


begin('احتمال ثابت، تعداد متفاوت خطاها')
t(800, 185, 'فرض مثال: احتمال خطا در هر درخواست یک در میلیون است', 37)
for n, label, count in [(1,'یک میلیون درخواست','۱'),(10,'ده میلیون درخواست','۱۰')]:
    y = 310 if n == 1 else 465
    t(249,y,label,38,ink)
    for i in range(n):
        box(488+i*99,y-45,83,90,sea,16)
    t(1515,y,count,44,sea)
t(800,593,'هر مربع یک خطای مورد انتظار است؛ تعداد واقعی ممکن است متفاوت باشد.',35)
save(0)


def matrix(title, labels, states, note):
    begin(title, 790)
    for i, key in enumerate(('A','B','C')):
        t(610+i*360,188,key,48)
    for j, label in enumerate(labels):
        y = 300+j*133
        t(212,y,label,38)
        for i in range(3):
            state = states[j][i]
            box(446+i*360,y-54,330,108,[sand,mint,white][state],18)
            t(611+i*360,y,words[state],37,[orange,sea,ink][state])
    t(800,706,note,35)


words = ['در حال ارتقا','فعال']
matrix('ارتقای تدریجی، هر بار یک گره',['گام اول','گام دوم','گام سوم'],
       [[0,1,1],[1,0,1],[1,1,0]],'فرض مثال: دو گره برای خدمت‌رسانی کافی‌اند. هر گره پیش از گام بعدی بازمی‌گردد.')
save(1)
begin('تأیید دریافت در هسته و پاسخ برنامه', 610)
for x, label in [(225,'بافر دریافت'),(800,'تأیید هسته'),(1375,'اطلاع به برنامه')]:
    box(x-198,180,396,110,sea)
    t(x,232,label,39,white)
for x in (435,1010):
    c.arrow(x,x+150,235)
for y, first, last, bg, fg in [(380,'خرابی پیش از پردازش','موفقیت تأیید نشده است',sand,orange),(516,'پردازش موفق و ارسال پاسخ مثبت','با دریافت پاسخ، موفقیت معلوم است',mint,sea)]:
    box(38,y-52,690,104,bg)
    box(872,y-52,690,104,bg)
    t(383,y,first,34,fg)
    t(1217,y,last,34,fg)
    c.arrow(740,858,y,fg)
save(3)
words = ['قطع','برقرار','خود گره']
matrix('آیا فرستنده به گیرنده دسترسی دارد؟',['A','B','C'],
       [[2,1,0],[1,2,1],[0,1,2]],'سطر، فرستنده را نشان می‌دهد و ستون، گیرنده را.')
save(4)

begin('دو مهلت انتظار روی یک محور زمان', 680)
for y, label in [(295, 'گره سالم'), (490, 'گره خراب')]:
    t(165, y, label, 40)
    c.arrow(330, 1530, y, ink)
    for tick in range(10):
        x = 330 + tick * 125
        c.D.line((x, y-12, x, y+12), ink, 4)
        t(x, y+43, str(tick), 27)
for tick, title, col in [(2,'مهلت کوتاه',orange),(8,'مهلت بلند',sea)]:
    x=330+tick*125
    t(x,185,title,36,col)
    for y in range(220,553,25):
        if 315 <= y <= 355 or y >= 520: continue
        c.D.line((x,y,x,y+14),col,6)
c.D.ellipse((937,277,973,313),fill=sea)
t(955,235,'پاسخ',35,sea)
t(955,432,'بدون پاسخ',35,orange)
t(800,610,'زمان از ارسال درخواست، برحسب واحد فرضی',34)
save(5)
