import pandas as pd
from scipy.stats import chi2_contingency
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages

# خواندن فایل top5000product.csv با تعیین نوع داده برای ستون ها
df_products = pd.read_csv('top5000product.csv', dtype={'AvgNumShops': 'float64'})

# پیدا کردن دسته‌بندی با بیشترین تکرار
most_frequent_category = df_products['CategoryName'].value_counts().index[0]
print(f"دسته‌بندی با بیشترین تکرار: {most_frequent_category}")

# بررسی ارتباط با ستون‌های عددی
numeric_columns = ['MinPrice', 'MaxPrice', 'AvgPrice', 'MinumShops', 'MaxNumShops', 'AvgNumShops']
results = []
for column in numeric_columns:
    try:
        contingency_table = pd.crosstab(df_products['CategoryName'], df_products[column])
        chi2, p, dof, expected = chi2_contingency(contingency_table)
        results.append([column, chi2, p])
        print(f"ارتباط بین CategoryName و {column}:")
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

# رسم نمودار میله‌ای برای Chi2 و ذخیره به عنوان تصویر و PDF
plt.figure(figsize=(10, 6))
sns.barplot(x='ستون', y='Chi2', data=results_df)
plt.title('Chi2 Values for Correlation between CategoryName and Numeric Columns')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('chi2_barplot.png')
plt.show()

# ذخیره نمودار در فایل PDF
with PdfPages('chi2_barplot.pdf') as pdf:
    plt.figure(figsize=(10, 6))
    sns.barplot(x='ستون', y='Chi2', data=results_df)
    plt.title('Chi2 Values for Correlation between CategoryName and Numeric Columns')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    pdf.savefig()