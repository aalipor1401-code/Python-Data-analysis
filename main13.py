from graphviz import Digraph
import os

# تنظیمات کلی
FONT_NAME = 'B Koodak'  # استفاده از فونت استاندارد برای سازگاری بیشتر
OUTPUT_NAME = 'ecommerce_graph_with_relations'
# تعیین پوشه خروجی در کنار فایل اجرایی
try:
    OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
except NameError:
    OUTPUT_DIR = os.getcwd() # برای اجرا در محیط‌های تعاملی مانند Jupyter

# مسیر کامل خروجی
png_path = os.path.join(OUTPUT_DIR, OUTPUT_NAME + '.png')
svg_path = os.path.join(OUTPUT_DIR, OUTPUT_NAME + '.svg')
pdf_path = os.path.join(OUTPUT_DIR, OUTPUT_NAME + '.pdf')

# رنگ‌بندی حرفه‌ای
colors = {
    'root_fill': '#2d3e50',
    'outcome_fill': '#16a085',
    'default_fill': '#EAF2F8',
    'font_light': 'white',
    'font_dark': 'black',
    'border_edge': '#424242',
    'highlight_fill': '#c0392b',
}

# ساخت گراف
dot = Digraph('ECommerceGraphWithRelations', format='png', engine='dot')
dot.attr(
    rankdir='TB',
    charset='UTF-8',
    dpi='300',
    fontname=FONT_NAME,
    nodesep='0.5',
    ranksep='1.0'
)

# تنظیمات گره‌ها و یال‌ها
dot.attr('node', shape='ellipse', style='filled', fontcolor=colors['font_dark'],
         fillcolor=colors['default_fill'], color=colors['border_edge'], fontsize='12')
# --- تغییر: اضافه کردن تنظیمات برای لیبل روی یال‌ها ---
dot.attr('edge', color=colors['border_edge'], penwidth='1.5', fontsize='8', fontcolor=colors['border_edge'])


# === تعریف گره‌ها و ارتباطات با لیبل ===

# ریشه
dot.node('root', 'تجارت الکترونیکی', fillcolor=colors['root_fill'], fontcolor=colors['font_light'],
         fontsize='16', penwidth='2')

# فروشگاه اینترنتی
dot.edge('root', 'فروشگاه اینترنتی', label='has-a')
dot.edge('فروشگاه اینترنتی', 'خدمات پس از فروش', label='has-a')
dot.edge('خدمات پس از فروش', 'تحلیل و کنترل عملکرد', label='has-a')
dot.edge('فروشگاه اینترنتی', 'افزایش فروش', label='has-a')
dot.edge('افزایش فروش', 'بهینه‌سازی صفحه محصول', label='has-a')
dot.edge('فروشگاه اینترنتی', 'تجربه کاربری', label='has-a')
dot.edge('تجربه کاربری', 'طراحی رابط کاربری', label='has-a')
dot.edge('فروشگاه اینترنتی', 'بهینه‌سازی سرعت سایت', label='has-a')
dot.edge('بهینه‌سازی سرعت سایت', 'بهینه‌سازی تصاویر', label='has-a')
dot.edge('بهینه‌سازی تصاویر', 'استفاده از فرمت WebP', label='is-a')
dot.edge('بهینه‌سازی سرعت سایت', 'کش (Cache) کردن محتوا', label='has-a')
dot.edge('کش (Cache) کردن محتوا', 'استفاده از شبکه توزیع محتوا (CDN)', label='is-a')

# بازاریابی دیجیتال
dot.edge('root', 'بازاریابی دیجیتال', label='has-a')
dot.edge('بازاریابی دیجیتال', 'تبلیغات هدفمند', label='has-a')
dot.edge('تبلیغات هدفمند', 'تبلیغات آنلاین', label='is-a')
dot.edge('تبلیغات آنلاین', 'افزایش نرخ تبدیل', label='has-a')
dot.edge('بازاریابی دیجیتال', 'بازاریابی محتوا', label='has-a')
dot.edge('بازاریابی محتوا', 'ارتباط با مشتریان', label='has-a')
dot.edge('بازاریابی دیجیتال', 'بازاریابی شبکه‌های اجتماعی', label='has-a')
dot.edge('بازاریابی شبکه‌های اجتماعی', 'افزایش آگاهی از برند', label='has-a')
dot.edge('ارتباط با مشتریان', 'بازاریابی ایمیلی', label='is-a')
dot.edge('بازاریابی ایمیلی', 'اتوماسیون بازاریابی', label='has-a')
dot.edge('ارتباط با مشتریان', 'پشتیبانی آنلاین (چت زنده)', label='is-a')
dot.edge('پشتیبانی آنلاین (چت زنده)', 'استفاده از ربات‌های گفتگو (Chatbot)', label='is-a')

# امنیت سایبری
dot.edge('root', 'امنیت سایبری', label='has-a')
dot.edge('امنیت سایبری', 'مدیریت تهدید و ریسک', label='has-a')
dot.edge('مدیریت تهدید و ریسک', 'ابزارهای جلوگیری و کشف حمله', label='has-a')
dot.edge('امنیت سایبری', 'حفاظت اطلاعات', label='has-a')
dot.edge('حفاظت اطلاعات', 'تشخیص هویت دیجیتال', label='has-a')
dot.edge('تشخیص هویت دیجیتال', 'شناسایی تهدیدات', label='has-a')
dot.edge('شناسایی تهدیدات', 'کاهش تهدیدها', label='has-a')
dot.edge('کاهش تهدیدها', 'آموزش امنیت به کاربران', label='is-a')
dot.edge('آموزش امنیت به کاربران', 'شبیه‌سازی حملات فیشینگ', label='has-a')
dot.edge('کاهش تهدیدها', 'به‌روزرسانی مداوم نرم‌افزارها ', label='is-a')
dot.edge('به‌روزرسانی مداوم نرم‌افزارها ', 'مدیریت آسیب‌پذیری‌ها', label='has-a')

# بهینه‌سازی قیمت و درآمد
dot.edge('root', 'بهینه‌سازی قیمت و درآمد', label='has-a')
dot.edge('بهینه‌سازی قیمت و درآمد', 'اقتصادسنجی', label='has-a')
dot.edge('اقتصادسنجی', 'مدل‌سازی تقاضا', label='has-a')
dot.edge('مدل‌سازی تقاضا', 'الگوهای کشش قیمت', label='has-a')
dot.edge('الگوهای کشش قیمت', 'تحلیل رقبا', label='has-a')
dot.edge('تحلیل رقبا', 'تغییرات داینامیک قیمت', label='has-a')
dot.edge('تغییرات داینامیک قیمت', 'مدل‌های یادگیری ماشین', label='has-a')
dot.edge('مدل‌های یادگیری ماشین', 'پیش‌بینی قیمت', label='has-a', style='bold', color=colors['highlight_fill'])

# گره نهایی به رنگ سبز تیره
dot.node('پیش‌بینی قیمت', style='filled', fillcolor=colors['outcome_fill'], fontcolor=colors['font_light'])

# لجستیک هوشمند
dot.edge('root', 'لجستیک هوشمند', label='has-a')
dot.edge('لجستیک هوشمند', 'کاهش تأخیر', label='has-a')
dot.edge('لجستیک هوشمند', 'ردیابی سفارش', label='has-a')
dot.edge('لجستیک هوشمند', 'بهینه‌سازی مسیر ارسال', label='has-a')
dot.edge('لجستیک هوشمند', 'تحلیل داده', label='has-a')
dot.edge('کاهش تأخیر', 'مدیریت هوشمند انبار (WMS)', label='has-a')
dot.edge('مدیریت هوشمند انبار (WMS)', 'چیدمان بهینه کالا و پیش‌بینی موجودی', label='has-a')
dot.edge('چیدمان بهینه کالا و پیش‌بینی موجودی', 'استفاده از ربات‌های انباردار (AGV)', label='is-a')
dot.edge('استفاده از ربات‌های انباردار (AGV)', 'افزایش سرعت پردازش سفارشات', label='has-a')
dot.edge('ردیابی سفارش', 'اطلاع‌رسانی لحظه‌ای به مشتری', label='has-a')
dot.edge('اطلاع‌رسانی لحظه‌ای به مشتری', 'ارسال خودکار پیامک و ایمیل', label='is-a')
dot.edge('ارسال خودکار پیامک و ایمیل', 'ارائه نقشه زنده و موقعیت‌یاب', label='has-a')
dot.edge('ارائه نقشه زنده و موقعیت‌یاب', 'یکپارچه‌سازی با APIهای نقشه', label='has-a')
dot.edge('بهینه‌سازی مسیر ارسال', 'الگوریتم‌های مسیریابی هوشمند', label='has-a')
dot.edge('الگوریتم‌های مسیریابی هوشمند', 'در نظر گرفتن ترافیک لحظه‌ای و شرایط آب و هوا', label='has-a')
dot.edge('در نظر گرفتن ترافیک لحظه‌ای و شرایط آب و هوا', 'بهینه‌سازی مصرف سوخت', label='has-a')
dot.edge('بهینه‌سازی مصرف سوخت', 'تحلیل الگوی رانندگی', label='has-a')
dot.edge('تحلیل داده', 'پیش‌بینی زمان تحویل (ETA)', label='has-a')
dot.edge('پیش‌بینی زمان تحویل (ETA)', 'تحلیل عملکرد ناوگان و رانندگان', label='has-a')
dot.edge('تحلیل عملکرد ناوگان و رانندگان', 'سیستم امتیازدهی به رانندگان', label='has-a')
dot.edge('سیستم امتیازدهی به رانندگان', 'برنامه‌های تشویقی و آموزشی', label='has-a')

# === ذخیره گراف در فرمت‌های مختلف ===
try:
    dot.render(os.path.join(OUTPUT_DIR, OUTPUT_NAME), format='png', view=True, cleanup=True)
    dot.render(os.path.join(OUTPUT_DIR, OUTPUT_NAME), format='svg', cleanup=True)
    dot.render(os.path.join(OUTPUT_DIR, OUTPUT_NAME), format='pdf', cleanup=True)

    print("✅ گراف نهایی با موفقیت ذخیره شد.")
    print(f"📁 مسیر فایل PNG: {png_path}")
    print(f"📁 مسیر فایل SVG: {svg_path}")
    print(f"📁 مسیر فایل PDF: {pdf_path}")
except Exception as e:
    print(f"❌ خطایی در ذخیره فایل رخ داد: {e}")
    print("لطفاً از نصب بودن کتابخانه 'graphviz' و نرم‌افزار آن اطمینان حاصل کنید.")