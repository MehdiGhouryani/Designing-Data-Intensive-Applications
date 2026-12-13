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
