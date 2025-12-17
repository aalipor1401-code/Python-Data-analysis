import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# خواندن فایل اکسل
df = pd.read_excel('product_patterns.xlsx')

# محاسبه تعداد بازیابی هر محصول
retrieval_counts = df['Product'].value_counts()

# رسم نمودار باکس پلات
plt.figure(figsize=(8, 6))
sns.boxplot(x=retrieval_counts)
plt.title('Product Retrieval Count Distribution (Boxplot)')
plt.xlabel('Retrieval Count')
plt.show()

# رسم نمودار هیستوگرام
plt.figure(figsize=(8, 6))
sns.histplot(retrieval_counts, bins=20)
plt.title('Product Retrieval Count Distribution (Histogram)')
plt.xlabel('Retrieval Count')
plt.ylabel('Number of Products')
plt.show()

# شناسایی الگوها
print('Pattern Analysis:')
print(retrieval_counts.describe())