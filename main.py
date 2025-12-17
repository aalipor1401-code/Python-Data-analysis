import pandas as pd
import numpy as np
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors

# خواندن داده‌ها از فایل CSV با encoding و جداکننده مناسب
file_path = r"C:\Users\ali\Desktop\top5000Query.csv"  # مسیر فایل CSV خود را جایگزین کنید
df = pd.read_csv(file_path, encoding='utf-8')  # اگر encoding متفاوت است، آن را تغییر دهید

# بررسی وجود ستون ClickedResults
if 'ClickedResults' not in df.columns:
    print("ستون ClickedResults در فایل CSV یافت نشد.")
    print("نام ستون‌های موجود:", df.columns)  # نمایش نام ستون‌ها برای بررسی
else:
    # تبدیل ستون ClickedRank به نوع داده عددی
    df['ClickedRank'] = pd.to_numeric(df['ClickedRank'], errors='coerce')

    # محاسبه طول لیست Result
    df['Result_length'] = df['Result'].apply(lambda x: len(x.split(',')))

    # محاسبه تعداد کلیک‌های ClickedResults
    df['ClickedResults_count'] = df['ClickedResults'].apply(lambda x: len(x.split(',')))

    # محاسبه نسبت کلیک‌ها به طول لیست
    df['Click_ratio'] = df['ClickedResults_count'] / df['Result_length']

    # شناسایی داده‌های پرت بر اساس ClickedRank
    outliers_rank = df[(df['ClickedRank'] > 50) | (df['ClickedRank'] < 1)]

    # شناسایی داده‌های پرت بر اساس نسبت کلیک‌ها
    outliers_ratio = df[(df['Click_ratio'] == 1) | (df['Click_ratio'] < 0.01)]

    # حذف داده‌های پرت
    df_cleaned = df[~df.index.isin(outliers_rank.index) & ~df.index.isin(outliers_ratio.index)]

    # نمایش داده‌های پاکسازی شده
    print(df_cleaned)

    # ذخیره داده‌های پاکسازی شده در فایل اکسل جدید
    df_cleaned.to_excel("cleaned_data.xlsx", index=False)

    # ایجاد لیست داده‌ها برای جدول PDF
    data = [df_cleaned.columns.tolist()] + df_cleaned.values.tolist()

    # ایجاد جدول PDF
    table = Table(data)

    # ایجاد استایل برای جدول PDF
    style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                       ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                       ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                       ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                       ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                       ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                       ('GRID', (0, 0), (-1, -1), 1, colors.black)])

    # اعمال استایل به جدول PDF
    table.setStyle(style)

    # ایجاد فایل PDF
    doc = SimpleDocTemplate("output.pdf", pagesize=letter)
    elements = [table]
    doc.build(elements)

    print("فایل PDF با نام output.pdf ایجاد شد.")