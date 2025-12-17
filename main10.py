import pandas as pd
from scipy.stats import chi2_contingency
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages

# خواندن فایل top5000product.csv
df = pd.read_csv('top5000product.csv')

# 1. حذف داده‌های تکراری
df_no_duplicates = df.drop_duplicates()
print("تعداد ردیف‌های بعد از حذف داده‌های تکراری:", len(df_no_duplicates))

# 2. حذف داده‌های غیرکامل (Missing Data)
df_cleaned = df_no_duplicates.dropna()
print("تعداد ردیف‌های بعد از حذف داده‌های غیرکامل:", len(df_cleaned))

# ذخیره فایل تمیز شده به صورت اکسل
df_cleaned.to_excel('cleaned_top5000product.xlsx', index=False)
print("فایل تمیز شده به صورت cleaned_top5000product.xlsx ذخیره شد.")

# ذخیره فایل تمیز شده به صورت CSV
df_cleaned.to_csv('cleaned_top5000product.csv', index=False, encoding='utf-8')
print("فایل تمیز شده به صورت cleaned_top5000product.csv ذخیره شد.")

# پیدا کردن دسته‌بندی با بیشترین تکرار در داده‌های تمیز شده
most_frequent_category = df_cleaned['CategoryName'].value_counts().index[0]
print(f"\nدسته‌بندی با بیشترین تکرار در داده‌های تمیز شده: {most_frequent_category}")

# بررسی ارتباط با ستون‌های عددی در داده‌های تمیز شده
numeric_columns = ['MinPrice', 'MaxPrice', 'AvgPrice', 'MinumShops', 'MaxNumShops', 'AvgNumShops']
results = []
for column in numeric_columns:
    try:
        contingency_table = pd.crosstab(df_cleaned['CategoryName'], df_cleaned[column])
        chi2, p, dof, expected = chi2_contingency(contingency_table)
        results.append([column, chi2, p])
        print(f"ارتباط بین CategoryName و {column} (در داده‌های تمیز شده):")
        print(f"Chi2 = {chi2}, p = {p}")
        if p < 0.05:
            print("ارتباط معنادار وجود دارد.")
        else:
            print("ارتباط معنادار وجود ندارد.")
    except KeyError:
        print(f"ستون {column} در فایل CSV وجود ندارد.")

# ایجاد DataFrame برای نتایج و ذخیره در فایل اکسل
results_df = pd.DataFrame(results, columns=['ستون', 'Chi2', 'p-value'])
results_df.to_excel('chi2_results.xlsx', index=False)
print("نتایج آزمون Chi-Square در chi2_results.xlsx ذخیره شد.")

# رسم نمودار میله‌ای برای Chi2 و ذخیره به عنوان تصویر و PDF
plt.figure(figsize=(10, 6))
sns.barplot(x='ستون', y='Chi2', data=results_df)
plt.title('Chi2 Values for Correlation between CategoryName and Numeric Columns (Cleaned Data)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('chi2_barplot.png')
plt.show()

with PdfPages('chi2_barplot.pdf') as pdf:
    plt.figure(figsize=(10, 6))
    sns.barplot(x='ستون', y='Chi2', data=results_df)
    plt.title('Chi2 Values for Correlation between CategoryName and Numeric Columns (Cleaned Data)')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    pdf.savefig()
print("نمودار Chi2 به صورت chi2_barplot.png و chi2_barplot.pdf ذخیره شد.")