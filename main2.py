import pandas as pd

# خواندن داده‌ها از فایل CSV
file_path = r"C:\Users\ali\Desktop\top5000product.csv"  # مسیر فایل CSV خود را جایگزین کنید
df = pd.read_csv(file_path, encoding='utf-8')  # اگر encoding متفاوت است، آن را تغییر دهید

# بررسی وجود ستون Category
if 'CategoryName' not in df.columns:
    print("ستون CategoryName در فایل CSV یافت نشد.")
    print("نام ستون‌های موجود:", df.columns)
else:
    # محاسبه تعداد کالا در هر کتگوری
    category_counts = df['CategoryName'].value_counts()

    # ایجاد دسته‌ها (bins)
    bins = [0, 10, 50, 100, float('inf')]
    labels = ['0-10 کالا', '11-50 کالا', '51-100 کالا', 'بیش از 100 کالا']

    # دسته‌بندی کتگوری‌ها
    category_bins = pd.cut(category_counts, bins=bins, labels=labels, right=False)

    # نمایش نتایج
    print(category_bins)
    # ذخیره نتیجه در فایل اکسل
    category_bins.to_excel("category_bins.xlsx")

    print("نتیجه در فایل category_bins.xlsx ذخیره شد.")