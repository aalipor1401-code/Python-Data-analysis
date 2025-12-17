import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# خواندن فایل top5000product.csv
df_products = pd.read_csv('top5000product.csv')

# محاسبه میانگین قیمت هر کالا بر اساس CategoryName
average_prices = df_products.groupby('CategoryName')['AvgPrice'].mean()

# رسم نمودار Boxplot و ذخیره به عنوان تصویر
plt.figure(figsize=(8, 6))
sns.boxplot(y=average_prices)
plt.title('Boxplot of Average Product Prices')
plt.ylabel('Average Price')
plt.savefig('boxplot_average_prices.png')  # ذخیره به عنوان تصویر
plt.show()

# رسم نمودار Violin plot و ذخیره به عنوان تصویر
plt.figure(figsize=(8, 6))
sns.violinplot(y=average_prices)
plt.title('Violin Plot of Average Product Prices')
plt.ylabel('Average Price')
plt.savefig('violinplot_average_prices.png')  # ذخیره به عنوان تصویر
plt.show()

# ذخیره آمار توصیفی در فایل اکسل
average_prices.describe().to_excel('average_prices_statistics.xlsx')