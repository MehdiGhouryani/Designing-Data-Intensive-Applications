"""Generate the translator-added explanatory figures for chapter four."""
from PIL import Image, ImageDraw, ImageFont
import subprocess
from pathlib import Path
OUT = Path("figures")
OUT.mkdir(exist_ok=True)
INK, SEA, ORANGE = "#112E49", "#006C68", "#AC471B"
PAPER, MINT, SAND, WHITE = "#F3F7F9", "#BDE9E0", "#FCE1C0", "#FFFFFF"
PALE, GREY = "#E6EEF3", "#587189"

def font(size, bold=True, latin=False):
    family = ("DejaVu Sans" if latin else "Noto Sans Arabic") + (":style=Bold" if bold else "")
    path = subprocess.check_output(["fc-match", "-f", "%{file}", family], text=True).strip()
    return ImageFont.truetype(path, size)

def text(draw, x, y, value, size=32, color=INK, bold=True):
    latin = value.isascii()
    draw.text((x, y), value, font=font(size, bold, latin), fill=color,
              anchor="mm", direction="ltr" if latin else "rtl",
              language="en" if latin else "ar")

def box(draw, x, y, width, height, color=WHITE, radius=20):
    draw.rounded_rectangle((x, y, x + width, y + height), radius=radius, fill=color)

def arrow(draw, x1, y1, x2, y2, color=SEA, width=6):
    import math
    draw.line((x1, y1, x2, y2), fill=color, width=width)
    angle = math.atan2(y2-y1, x2-x1)
    length, half = 20, 12
    draw.polygon([(x2, y2),
                  (x2-length*math.cos(angle)+half*math.sin(angle), y2-length*math.sin(angle)-half*math.cos(angle)),
                  (x2-length*math.cos(angle)-half*math.sin(angle), y2-length*math.sin(angle)+half*math.cos(angle))],
                 fill=color)

def start(height, title, subtitle):
    image = Image.new("RGB", (1600, height), PAPER)
    draw = ImageDraw.Draw(image)
    text(draw, 800, 54, title, 42, INK)
    text(draw, 800, 105, subtitle, 27, GREY, False)
    return image, draw

def panel(draw, x, y, width, height, title, color=INK):
    box(draw, x, y, width, height)
    box(draw, x+12, y+12, width-24, 72, color, 17)
    text(draw, x+width//2, y+48, title, 32, WHITE)

def save(image, name):
    image = image.resize((1200, 525), Image.Resampling.LANCZOS)
    image = image.quantize(colors=12, method=Image.Quantize.FASTOCTREE)
    image.save(OUT / (name + ".png"), optimize=True)

# 04-05: a secondary key can map to several row identifiers.
im, d = start(690, "نمایهٔ ثانویه می‌تواند به چند ردیف اشاره کند",
              "نمونه‌ای ساده از نمایه‌سازی کاربران بر اساس شهر")
panel(d, 22, 145, 500, 510, "جدول کاربران", INK)
cols = [(85, "شناسه"), (210, "نام"), (390, "شهر")]
for x, label in cols: text(d, x, 250, label, 27, SEA)
rows = [("۱۰۱", "سارا", "تهران"), ("۱۰۲", "امیر", "شیراز"),
        ("۱۰۳", "نیما", "تهران"), ("۱۰۴", "لیلا", "تبریز")]
for i, row in enumerate(rows):
    y = 320 + i*76
    box(d, 48, y-31, 448, 60, MINT if i%2 == 0 else PALE, 10)
    for (x, _), value in zip(cols, row): text(d, x, y, value, 27)
arrow(d, 530, 400, 570, 400, ORANGE)
panel(d, 580, 145, 470, 510, "نمایه بر اساس شهر", SEA)
for i, (city, ids) in enumerate([("تهران", "۱۰۱ و ۱۰۳"), ("شیراز", "۱۰۲"), ("تبریز", "۱۰۴")]):
    y = 300 + i*105
    box(d, 612, y-39, 405, 78, SAND if i == 0 else PALE, 13)
    text(d, 720, y, city, 31)
    text(d, 910, y, ids, 29, ORANGE if i == 0 else SEA)
arrow(d, 1058, 400, 1097, 400, ORANGE)
panel(d, 1105, 145, 470, 510, "دو راه برای یکتا کردن مدخل‌ها", INK)
box(d, 1135, 245, 410, 145, MINT, 16)
text(d, 1340, 282, "فهرست شناسه‌ها", 28, SEA)
text(d, 1340, 337, "تهران شامل ۱۰۱ و ۱۰۳", 28)
box(d, 1135, 425, 410, 145, SAND, 16)
text(d, 1340, 462, "افزودن شناسه به کلید", 28, ORANGE)
text(d, 1340, 517, "تهران-۱۰۱ و تهران-۱۰۳", 25)
text(d, 800, 670, "در هر دو روش، هر ردیف قابل‌شناسایی است.", 26, SEA)
save(im, "04-05")

# 04-06: clustered, heap-reference, and covering indexes.
im, d = start(720, "سه شیوهٔ نگهداری داده در کنار کلید نمایه",
              "انتخاب ساختار بر میزان خواندن، فضای ذخیره‌سازی و هزینهٔ نوشتن اثر می‌گذارد")
panel(d, 20, 145, 500, 535, "نمایهٔ خوشه‌ای", SEA)
text(d, 270, 175, "کلید و خودِ ردیف", 25, SEA)
for i, (key, name, city) in enumerate([("۱۰۱","سارا","تهران"),("۱۰۲","امیر","شیراز"),("۱۰۳","نیما","تهران")]):
    y = 270 + i*95
    box(d, 50, y-36, 440, 70, MINT if i%2 == 0 else PALE, 12)
    text(d, 115, y, key, 25); text(d, 270, y, name, 27); text(d, 420, y, city, 25, SEA)
text(d, 270, 585, "دادهٔ اصلی داخل ساختار نمایه است", 25, SEA)
text(d, 270, 635, "نمونه: کلید اصلی اینودبی", 24, GREY, False)

panel(d, 550, 145, 500, 535, "نمایه با ارجاع به فایل ردیف‌ها", INK)
text(d, 800, 178, "کلید ← نشانی رکورد", 25)
for i, (key, address) in enumerate([("۱۰۱","نشانی ۱"),("۱۰۲","نشانی ۲"),("۱۰۳","نشانی ۳")]):
    y = 265 + i*72
    box(d, 590, y-27, 410, 55, SAND if i == 0 else PALE, 10)
    text(d, 690, y, key, 27); text(d, 890, y, address, 26, ORANGE)
text(d, 800, 495, "فایل ردیف‌ها؛ بدون ترتیب کلید", 25)
for i, (address, row) in enumerate([("نشانی ۱","سارا، تهران"),("نشانی ۲","امیر، شیراز"),("نشانی ۳","نیما، تهران")]):
    y = 545 + i*42
    text(d, 690, y, address, 22, ORANGE); text(d, 900, y, row, 23)
text(d, 800, 670, "نمونه: پستگرس", 24, GREY, False)

panel(d, 1080, 145, 500, 535, "نمایهٔ پوشاننده", ORANGE)
text(d, 1330, 178, "کلید + ستون‌های لازم", 25, ORANGE)
for i, (key, name, city) in enumerate([("۱۰۱","سارا","تهران"),("۱۰۲","امیر","شیراز"),("۱۰۳","نیما","تهران")]):
    y = 270 + i*95
    box(d, 1110, y-36, 440, 70, SAND if i == 0 else PALE, 12)
    text(d, 1170, y, key, 25); text(d, 1310, y, name, 25); text(d, 1450, y, city, 24, ORANGE)
text(d, 1330, 585, "پاسخ بدون مراجعه به فایل اصلی", 25, ORANGE)
text(d, 1330, 635, "فضای بیشتر؛ نوشتن پرهزینه‌تر", 23, GREY, False)
save(im, "04-06")

# 04-07: RAM reads with separate durability mechanisms.
im, d = start(740, "پایگاه دادهٔ درون‌حافظه‌ای چگونه دوام می‌آورد؟",
              "خواندن از حافظه انجام می‌شود؛ برای بازیابی پس از خرابی، باید تغییرها را ماندگار کرد")
panel(d, 30, 150, 490, 515, "برنامه و حافظهٔ اصلی", SEA)
box(d, 75, 250, 400, 105, PALE, 16)
text(d, 275, 303, "درخواست خواندن یا نوشتن", 29)
arrow(d, 275, 360, 275, 405, SEA)
box(d, 75, 415, 400, 145, MINT, 18)
text(d, 275, 458, "پایگاه داده در حافظه", 31, SEA)
text(d, 275, 512, "ساختارها و داده‌های فعال", 26)
text(d, 275, 615, "خواندن از حافظه", 26, SEA)

panel(d, 555, 150, 490, 515, "راه‌های حفظ دوام", INK)
methods = [("دفتر ثبت روی دیسک","افزودن تغییرها به انتهای دفتر ثبت"),
           ("تصویر لحظه‌ای","ذخیرهٔ دوره‌ای وضعیت"),
           ("تکثیر روی ماشین دیگر","بازیابی از گرهٔ همتا"),
           ("حافظهٔ پشتیبان‌دار","حفظ داده با سخت‌افزار ویژه")]
for i, (title, desc) in enumerate(methods):
    y = 245 + i*94
    box(d, 590, y-31, 420, 70, SAND if i%2 == 0 else PALE, 12)
    text(d, 800, y-9, title, 25)
    text(d, 800, y+19, desc, 21, ORANGE if i%2 == 0 else SEA, False)

panel(d, 1080, 150, 490, 515, "پس از راه‌اندازی دوباره", ORANGE)
box(d, 1115, 260, 420, 115, PALE, 16)
text(d, 1325, 300, "بازیابی تصویر لحظه‌ای", 27)
text(d, 1325, 342, "و بازپخش تغییرها", 27)
arrow(d, 1325, 385, 1325, 430, ORANGE)
box(d, 1115, 440, 420, 115, MINT, 16)
text(d, 1325, 480, "بازسازی وضعیت حافظه", 28, SEA)
text(d, 1325, 522, "و ادامهٔ خدمت‌دهی", 26, SEA)
text(d, 1325, 615, "یا دریافت وضعیت از گرهٔ همتا", 23, GREY, False)
arrow(d, 520, 415, 555, 415, SEA)
arrow(d, 1045, 415, 1080, 415, ORANGE)
text(d, 800, 700, "درون‌حافظه‌ای بودن به معنی بی‌دوام بودن نیست.", 29, SEA)
save(im, "04-07")
