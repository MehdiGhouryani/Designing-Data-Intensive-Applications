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
