from anytree import Node # سایر ایمپورت‌های anytree که نیاز دارید
from anytree.exporter import DotExporter
import subprocess
import os

# ------------------------------------------------------------------
# بخش تعریف ساختار درختی شما - همان کدی که قبلاً داشتید
# مثال خلاصه‌شده:
root = Node("تجارت الکترونیک")
d1 = Node("تحلیل داده‌محور", parent=root)
d2 = Node("نمادهای بازار", parent=root)
d3 = Node("بازارهای مالی", parent=root)
d4 = Node("کاربردهای یادگیری ماشین", parent=root)

d11 = Node("جمع‌آوری داده‌ها", parent=d1)
d12 = Node("پیش‌پردازش داده‌ها", parent=d1)
d21 = Node("روند نمادها", parent=d2)
d22 = Node("نوسان نمادها", parent=d2)
d31 = Node("بازار سهام", parent=d3)
d32 = Node("بازار ارز", parent=d3)
d41 = Node("یادگیری نظارت‌شده", parent=d4)
d42 = Node("یادگیری بدون نظارت", parent=d4)

Node("داده‌های تاریخی", parent=d11)
Node("داده‌های زمان واقعی", parent=d11)
n121 = Node("انتخاب ویژگی", parent=d12)
n122 = Node("نرمال‌سازی داده‌ها", parent=d12)
Node("تحلیل روند", parent=d21)
Node("مدل‌سازی نوسان", parent=d22)
Node("نمادهای سهام", parent=d31)
Node("نمادهای شاخص", parent=d31)
Node("جفت ارزها", parent=d32)
Node("احساسات بازار", parent=d32)
n411 = Node("مدل‌های رگرسیون", parent=d41)
n412 = Node("مدل‌های طبقه‌بندی", parent=d41)
n421 = Node("خوشه‌بندی", parent=d42)
n422 = Node("کاهش ابعاد", parent=d42)

Node("روش‌های Wrapper", parent=n121)
Node("روش‌های Filter", parent=n121)
Node("مقیاس‌بندی مین‌مکس", parent=n122)
Node("نرمال‌سازی Z-Score", parent=n122)
Node("رگرسیون خطی", parent=n411)
n4112 = Node("مدل‌های بهینه‌شده یادگیری ماشین", parent=n411)
Node("ماشین بردار پشتیبان (SVM)", parent=n412)
Node("جنگل تصادفی", parent=n412)
Node("K-میانگین", parent=n421)
Node("DBSCAN", parent=n421)
Node("تحلیل مؤلفه‌های اصلی (PCA)", parent=n422)
Node("t-SNE", parent=n422)
Node("پیش‌بینی قیمت", parent=n4112)
# پایان بخش تعریف ساختار درختی
# ------------------------------------------------------------------

exporter = DotExporter(root, graph="digraph", nodenamefunc=lambda node: node.name)
dot_content = "\n".join(list(exporter))

# مسیر دایرکتوری فعلی اسکریپت (معمولاً مسیر پروژه در پای چارم)
# __file__ به فایل فعلی اشاره دارد
script_dir = os.path.dirname(os.path.abspath(__file__))

# نام پایه برای فایل‌های خروجی (می‌توانید تغییر دهید)
base_output_filename = "tree_graph_export"

# مسیر فایل دات موقت را در همان پوشه اسکریپت قرار می‌دهیم
dot_file_path = os.path.join(script_dir, f"{base_output_filename}_temp.dot")

# مسیر فایل‌های خروجی PNG و PDF
output_png_path = os.path.join(script_dir, f"{base_output_filename}.png")
output_pdf_path = os.path.join(script_dir, f"{base_output_filename}.pdf")


try:
    print(f"محتوای فایل DOT در حال نوشته شدن در: {dot_file_path}")
    with open(dot_file_path, "w", encoding="utf-8") as f:
        f.write(dot_content)
    print("محتوای فایل DOT با موفقیت نوشته شد.")

    # --- تولید خروجی PNG ---
    command_png = ["dot", "-Tpng", dot_file_path, "-o", output_png_path]
    print(f"تلاش برای اجرای دستور PNG: {' '.join(command_png)}")
    process_png = subprocess.run(command_png, capture_output=True, text=True, check=False, encoding='utf-8', errors='replace')

    if process_png.returncode == 0:
        print(f"گراف PNG با موفقیت در مسیر زیر ایجاد شد: {output_png_path}")
    else:
        print("------------------- خطای تولید PNG --------------------")
        print(f"خطا در تولید گراف PNG. کد بازگشتی: {process_png.returncode}")
        print(f"Stdout (PNG): {process_png.stdout}")
        print(f"Stderr (PNG): {process_png.stderr}")
        print("------------------------------------------------------")

    # --- تولید خروجی PDF ---
    command_pdf = ["dot", "-Tpdf", dot_file_path, "-o", output_pdf_path]
    print(f"تلاش برای اجرای دستور PDF: {' '.join(command_pdf)}")
    process_pdf = subprocess.run(command_pdf, capture_output=True, text=True, check=False, encoding='utf-8', errors='replace')

    if process_pdf.returncode == 0:
        print(f"گراف PDF با موفقیت در مسیر زیر ایجاد شد: {output_pdf_path}")
    else:
        print("------------------- خطای تولید PDF --------------------")
        print(f"خطا در تولید گراف PDF. کد بازگشتی: {process_pdf.returncode}")
        print(f"Stdout (PDF): {process_pdf.stdout}") # ممکن است برای PDF خروجی باینری باشد اگر خطا دهد
        print(f"Stderr (PDF): {process_pdf.stderr}")
        print("------------------------------------------------------")

except FileNotFoundError:
    print("خطا: دستور 'dot' پیدا نشد. لطفاً مطمئن شوید Graphviz نصب شده و به PATH سیستم اضافه شده است.")
except Exception as e:
    print(f"یک استثنا در اسکریپت پایتون رخ داد: {e}")
finally:
    if os.path.exists(dot_file_path):
        try:
            os.remove(dot_file_path)
            print(f"فایل دات موقت {dot_file_path} حذف شد.")
        except Exception as e_del:
            print(f"خطا در حذف فایل دات موقت {dot_file_path}: {e_del}")