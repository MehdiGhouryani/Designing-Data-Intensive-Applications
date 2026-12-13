"""Reading diagrams for chapter four."""
from cloud import start, box, label as t, arrow, white, ink, sea, mint, orange, sand
import cloud as c


def save(name):
    c.im.save(f"figures/{name}.png", optimize=True)


def card(x, y, w, h, title, color=ink, size=36):
    box(x, y, w, h, white, 22)
    box(x + 12, y + 12, w - 24, 78, color, 16)
    t(x + w // 2, y + 50, title, size, white)

start(440)
for x,name,color in [(20,'Log',sea),(810,'B-Tree',ink)]:
    card(x,15,770,410,name,color)
    t(x+385,158,'افزودن نسخهٔ تازه' if x==20 else 'به‌روزرسانی درجا',38)
    box(x+42,220,285,120,sand)
    t(x+185,280,'42 : A',40,orange)
    arrow(x+342,x+423,280)
    box(x+436,220,292,120,mint)
    t(x+582,280,'42 : B',40,sea)
    t(x+385,382,'دو رکورد' if x==20 else 'یک رکورد',32)
save('04-00')

start(520)
card(18,15,1564,490,'db_get 42')
for i,(key,place,why) in enumerate([('12','Big Ben, London Eye','کلید دیگر'),('42','Golden Gate Bridge','مقدار قدیمی'),('42','Exploratorium','آخرین مقدار')]):
    y=176+i*124
    box(49,y-53,1502,106,('#EFF4F7',sand,mint)[i])
    t(150,y,key,44)
    t(660,y,place,40)
    t(1310,y,why,39,(ink,orange,sea)[i])
save('04-01')
