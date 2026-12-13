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
            for name,index in [('02',93),('02-tree',94),('04',99),('04-doc',100),('05',101)]:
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
