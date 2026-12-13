"""Persian diagrams for chapter 1. Figure 1-1 follows the authors' layout."""
import subprocess
def draw(name, body, direction="LR"):
    graph = '''digraph {
    graph [bgcolor="#F6FAFC",pad=.2, dpi=180, nodesep=.25, ranksep=.38]
    node [shape=box,style="rounded,filled",fontname="DejaVu Sans",fontsize=14,fillcolor="#DBF2EA",color="#73ABA9",fontcolor="#113651"]
    edge [color="#176D74",fontname="DejaVu Sans",fontsize=11,arrowsize=.74]
    '''
    subprocess.run(["dot","-Tpng","-o",f"figures/{name}.png"],input=(graph+"rankdir="+direction+";"+body+"}").encode(),check=True)

draw("01-02", '''
"OLTP" -> "کلید فروش" -> "یک رکورد فروش"
"OLAP" -> "فروش‌های ژانویه" -> "جمع درآمد هر فروشگاه"
''')
draw("01-03", '''
node [fillcolor="#FDEBCF"]
"مشتری" -> "فروشگاه اینترنتی" -> "فروش"
"انباردار" -> "برنامهٔ مدیریت موجودی" -> "موجودی"
"رانندهٔ کامیون" -> "مسیریاب خودرو" -> "داده‌های جغرافیایی"
node [shape=cylinder,fillcolor="#DEEFF8"]
"فروش"; "موجودی"; "داده‌های جغرافیایی"; "انبار داده"
node [shape=box,fillcolor="#DBF2EA"]
a [label="تبدیل"]; b [label="تبدیل"]; c [label="تبدیل"]
"فروش" -> a [label="استخراج"]
"موجودی" -> b [label="استخراج"]
"داده‌های جغرافیایی" -> c [label="استخراج"]
{a b c} -> "انبار داده" [label="بارگذاری"]
{rank=same; "تحلیلگر کسب‌وکار"; "انبار داده"}
"تحلیلگر کسب‌وکار" -> "انبار داده" [label="پرس‌وجو"]
''',"TB")
draw("lake", '''
"خریدها" -> "دریاچهٔ داده"
"دریاچهٔ داده" -> "انبار داده" -> "گزارش فروش"
"دریاچهٔ داده" -> "آموزش مدل" -> "پیشنهاد به کاربر"
''')
draw("01-04", '''
"پایگاه دادهٔ مرجع" [shape=cylinder,fillcolor="#163953",fontcolor="white"]
"پایگاه دادهٔ مرجع" -> {"حافظهٔ موقت" "نمایهٔ جست‌وجو" "نمای ذخیره‌شده"} [label="به‌روزرسانی"]
''')
