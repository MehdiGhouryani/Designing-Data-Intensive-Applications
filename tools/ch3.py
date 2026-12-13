"""Chapter 3 illustrations for data models and query languages."""
from cloud import start, box, label as t, arrow, white, ink, sea, mint, orange, sand
import cloud as c


def save(name):
    c.im.save(f"figures/{name}.png", optimize=True)


def card(x, y, w, h, title, color=ink, size=36):
    box(x, y, w, h, white, 22)
    box(x + 12, y + 12, w - 24, 78, color, 16)
    t(x + w // 2, y + 50, title, size, white)


# 03-00: each model translates the layer above into the language below.
start(570)
for i,(name,detail) in enumerate([
    ('جهان واقعی','افراد، کالاها و کنش‌ها'),
    ('مدل برنامه','اشیا و ساختارهای داده'),
    ('مدل عمومی داده','سند، جدول یا گراف'),
    ('ذخیره‌سازی','بایت‌ها در حافظه، روی دیسک یا در شبکه'),
    ('سخت‌افزار','جریان برق، پالس نور یا میدان مغناطیسی')]):
    y=16+i*111
    box(37,y,492,90,sea if i%2 else ink)
    t(283,y+45,name,37,white)
    box(550,y,1013,90,white)
    t(1056,y+45,detail,36)
save("03-00")

# 03-01: successive ideas were absorbed into modern multi-model systems.
start(500)
items = [
    ("مدل شبکه‌ای", "دههٔ ۱۹۷۰"),
    ("شی‌گرا", "حدود ۱۹۹۰"),
    ("XML", "دههٔ ۲۰۰۰"),
    ("NoSQL", "دههٔ ۲۰۱۰"),
    ("مدل رابطه‌ای", "امروز"),
]
c.D.line((145, 250, 1455, 250), sea, 8)
for i, (name, era) in enumerate(items):
    x = 160 + i * 320
    c.D.ellipse((x - 18, 232, x + 18, 268), fill=orange if i < 4 else sea)
    card(x - 135, 42 if i % 2 == 0 else 294, 270, 146, name, ink if i < 4 else sea, 29)
    t(x, 214 if i % 2 == 0 else 468, era, 27, orange if i < 4 else sea)
save("03-01")


# 03-03: updating a duplicated value versus a single referenced entity.
start(565)
for i, (title, color) in enumerate([("عادی‌شده", sea), ("غیرعادی‌سازی‌شده", orange)]):
    x = 40 + i * 790
    card(x, 22, 730, 500, title, color, 37)
    if i == 0:
        box(x + 245, 150, 240, 110, mint, 18)
        t(x + 365, 185, "سازمان", 30, sea)
        t(x + 365, 228, "نشان تازه", 28, sea)
        for j in range(3):
            yy = 274 + j * 59
            box(x + 70, yy, 230, 46, white, 12)
            t(x + 185, yy + 22, "نمایهٔ " + "۱۲۳"[j], 25, ink)
            arrow(x + 305, x + 505, yy + 22, sea)
            t(x + 600, yy + 22, "شناسه", 25, sea)
        t(x + 365, 483, "یک نوشتن", 31, sea)
    else:
        for j in range(3):
            yy = 157 + j * 103
            box(x + 75, yy, 580, 74, sand, 14)
            t(x + 205, yy + 37, "نمایهٔ " + "۱۲۳"[j], 28, ink)
            t(x + 505, yy + 37, "نشان تازه", 28, orange)
        t(x + 365, 483, "سه نوشتن", 31, orange)
save("03-03")



# Optional local source for the numbered figures. Never store the book here.
if __name__ == "__main__":
    import sys
    if len(sys.argv)==2:
        import fitz
        with fitz.open(sys.argv[1]) as book:
            for name,index in [('02',93),('02-tree',94),('04',99),('04-doc',100),('05',101),('07',109)]:
                page=book[index]
                art=max(page.get_image_info(),key=lambda a:a['width'])
                page.get_pixmap(clip=art['bbox'],matrix=fitz.Matrix(4,4)).save('figures/03-'+name+'.png')

# V-03-06-A: sum animals, not observations.
start(584)
for x,w,name in [(32,584,'مشاهده‌ها'),(700,385,'فقط کوسه‌ها'),(1180,389,'جمع ماهانه')]:
    box(x,20,w,90,ink)
    t(x+w//2,65,name,38,white)
for i,(day,label) in enumerate([('Jan 03','۲ کوسه'),('Jan 10','۴ دلفین'),('Jan 21','۳ کوسه'),('Feb 02','۱ کوسه')]):
    y=182+i*110
    box(32,y-44,584,88,white)
    t(175,y,day,36)
    t(446,y,label,38)
    arrow(623,688,y,orange if i==1 else sea)
    box(700,y-44,385,88,sand if i==1 else mint)
    t(892,y,['۲','حذف','۳','۱'][i],39,orange if i==1 else sea)
for y in [182,402,512]:
    end=292 if y<500 else y
    c.D.line((1086,y,1130,y,1130,end),sea,5)
    arrow(1130,1176,end,sea)
for y,s in [(292,'ژانویه   ۵ کوسه'),(512,'فوریه   ۱ کوسه')]:
    box(1180,y-47,389,94,sea)
    t(1375,y,s,37,white)
save("03-06")

# V-03-08-A and V-03-09-A. Edge labels follow examples 3-3 to 3-5.
def vertex(x, y, w, name, col=ink):
    box(x-w//2, y-51, w, 102, col, 18)
    t(x, y, name, 34, white)

start(385)
for x, name, field, note in [(275,'Lucy','tail_vertex','مبدأ'),(1325,'Idaho','head_vertex','مقصد')]:
    vertex(x, 137, 435, name)
    t(x, 250, field, 36, sea)
    t(x, 323, note, 36)
arrow(494,1104,137,sea)
t(800,80,'BORN_IN',38,sea)
t(800,241,'یال تولد',38)
save('03-08')

start(610)
vertex(169,300,270,'Lucy')
for y,rel,names in [(148,'BORN_IN',['Idaho','United States']),(417,'LIVES_IN',['London','England','United Kingdom','Europe'])]:
    c.D.line((304,300,349,300,349,y),ink,6)
    arrow(349,495,y,ink)
    t(160,y,rel,32)
    vertex(667,y,340,names[0])
    arrow(839,1187,y,sea)
    t(1010,y-58,'WITHIN' if y==148 else 'WITHIN x 3',31,sea)
    vertex(1372,y,364,names[-1],sea)
t(1004,541,'London > England > United Kingdom > Europe',32,ink)
save('03-09')

# V-03-10-A: reverse traversal and intersection, using Figure 3-6.
start(560)
for x, label in [(215,'محدوده'),(600,'مکان'),(998,'افراد'),(1410,'اشتراک')]:
    t(x,70,label,40,sea)
for y, region, place, people, edge in [(193,'United States','Idaho','Lucy','born_in'),(419,'Europe','London','Lucy, Alain','lives_in')]:
    vertex(215,y,358,region)
    vertex(600,y,248,place)
    vertex(998,y,270,people,sea)
    arrow(395,474,y)
    arrow(726,862,y)
    t(795,y-42,edge,26)
    c.D.line((1134,y,1202,306),ink,6)
arrow(1202,1276,306,ink)
vertex(1410,306,260,'Lucy',orange)
t(800,521,'از محدوده به مکان، یال‌های ورودی را در جهت عکس دنبال می‌کنیم.',32)
save('03-10')

# V-03-11-A: literal versus a reference to another vertex.
start(500)
for x,name in [(216,'نهاد'),(740,'محمول'),(1300,'مفعول')]:
    t(x,57,name,40,ink)
for y,pred,obj,note,col in [(185,'birthYear','1989','مقدار عددی',orange),(385,'marriedTo','alain','رأس دیگر',sea)]:
    vertex(216,y,334,'lucy')
    arrow(390,1080,y,col)
    t(742,y-44,pred,38,col)
    vertex(1300,y,412,obj,col)
    t(1300,y+86,note,31,col)
save('03-11')

# Selection sets in Example 3-13 and the second response object.
start(415)
for x, path, name, color in [(30,'sender','Caleb',sea),(820,'replyTo.sender','Aaliyah',ink)]:
    card(x,20,750,375,path,color,40)
    t(x+375,182,'fullName',35,color)
    t(x+375,240,name,44)
    box(x+24,294,702,78,mint if x==30 else sand)
    t(x+375,333,'imageUrl = "https://..."' if x==30 else 'نشانی تصویر درخواست نشده است',33)
save('03-13')

# Figure 3-8. The cancellation belongs to another booking.
start(1270)
card(12,12,628,1246,'دفتر رویدادها')
events = [
 ('conference_created','2025-10-28 14:53:20',['name: Data-Intensive App Developers']),
 ('registrations_opened','2025-10-30 07:03:19',[]),
 ('seats_reserved','2025-10-30 07:06:01',['customer_id: 331','num_seats: 3','booking_id: 4001']),
 ('booking_payment_confirmed','2025-10-30 07:10:42',['customer_id: 331','paid_amount: 1497.00','paid_currency: USD']),
 ('booking_canceled','2025-10-31 21:52:35',['customer_id: 345','booking_id: 4003'])]
y=143
for name,stamp,fields in events:
    t(326,y,name,31,sea if name!='booking_canceled' else orange)
    for val in ['timestamp: '+stamp,'conf_id: 123',*fields]:
        y+=40
        t(326,y,val,28,ink,False)
    y+=62
t(326,1214,'...',36)
for y in [330,940]:
    arrow(651,740,y)
card(750,12,836,624,'نمای تأییدیهٔ رزرو مشتری',sea,33)
import json
booking=dict(booking_id=4001,conference_name='Data-Intensive App ...',paid_amount=1497.0,
             paid_currency='USD',unassigned_seats=1,assigned_seats=[
                 dict(badge_id=501,badge_name='Aaliyah'),dict(badge_id=502,badge_name='Caleb')])
lines=['{']+['  '+json.dumps(k)+': '+json.dumps(v)+',' for k,v in list(booking.items())[:-1]]
lines+=['  "assigned_seats": [','    '+json.dumps(booking['assigned_seats'][0])+',',
        '    '+json.dumps(booking['assigned_seats'][1]),'  ]','}']
assert json.loads('\n'.join(lines))==booking
for i,line in enumerate(lines):
    c.D.text((779,128+i*44),line,font=c.font(29,False,True),fill=ink)
card(750,660,836,598,'نمای داشبورد برگزارکننده',sea,31)
t(963,808,'صندلی‌های رزروشده',29)
t(1360,820,'ظرفیت سالن',28,orange)
for x in range(823,1470,26):
    c.D.line((x,858,x+13,858),orange,4)
for y in range(858,1120,24):
    c.D.line((1470,y,1470,y+12),orange,4)
arrow(820,1550,1120,ink)
c.D.line((820,1120,820,853),ink,6)
c.D.polygon([(804,863),(836,863),(820,838)],ink)
c.D.line([(873,1120),(920,1040),(1000,1040),(1030,1030),(1070,1030),(1130,1014),
          (1147,979),(1186,979),(1210,968),(1245,968),(1290,950),(1310,888)],sea,8)
t(910,1173,'آغاز ثبت‌نام',29)
t(1450,1173,'آغاز همایش',29)
t(1180,1210,'زمان',27)
save('03-14')

# Figure 3-9. Generate both representations from the same observations.
ratings=[
 (100,12,4,'2017-12-14'),(100,14,5,'2021-10-28'),(101,10,1,'2024-04-18'),
 (101,11,3,'2004-05-25'),(101,13,2,'2020-07-13'),(102,15,4,'2010-05-11'),
 (103,13,3,'2007-02-07'),(104,13,3,'2000-02-25'),(104,14,5,'2009-11-15'),
 (105,11,4,'2005-10-24'),(106,14,5,'2024-03-10')]
start(820)
card(10,10,674,800,'movie_ratings')
for i,row in enumerate([('user_id','movie_id','rating','date'),*ratings]):
    y=140+56*i
    if i%2: box(24,y-25,645,50,'#EAF4F6',8)
    for x,v in zip([96,255,395,556],row):
        t(x,y,str(v),27 if not i else 30,sea if not i else ink,not i)
arrow(696,827,415)
card(840,10,750,800,'شناسهٔ فیلم‌ها',sea)
t(920,155,'کاربر',30)
cells={(u,m):r for u,m,r,_ in ratings}
assert len(cells)==len(ratings)
for j in range(6):
    x=1040+j*97
    t(x,155,str(10+j),34,sea)
    for i in range(7):
        y=234+82*i
        if j==0: t(920,y,str(100+i),32)
        r=cells.get((100+i,10+j))
        box(x-44,y-37,88,74,mint if r else '#EFF3F6',10)
        if r: t(x,y,str(r),40,sea)
save('03-15')

start(510)
for i,(model,example) in enumerate([('Document','سند مستقل'),('Graph','مسیر چندمرحله‌ای'),('DataFrame','جدول عریض'),('Event Sourcing','تاریخچهٔ تغییرات')]):
    x,y=20+790*(i%2),15+250*(i//2)
    card(x,y,770,230,model,sea if i in (0,3) else ink)
    t(x+385,y+157,example,42)
save('03-16')
