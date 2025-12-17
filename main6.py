import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# خواندن فایل اکسل
df = pd.read_excel('product_patterns.xlsx')

# محاسبه تعداد دفعات بازیابی هر محصول
retrieval_counts = df['Product'].value_counts()

# محاسبه تعداد کلیک هر محصول
click_counts = df.groupby('Product')['Normalized_Click_Probability'].sum()

# ایجاد DataFrame برای نمایش نتایج
results_df = pd.DataFrame({
    'Retrieval_Count': retrieval_counts,
    'Click_Count': click_counts
})

# رسم نمودار Scatter plot
plt.figure(figsize=(8, 6))
sns.scatterplot(x='Retrieval_Count', y='Click_Count', data=results_df)
plt.title('Scatter Plot of Retrieval Count vs. Click Count')
plt.xlabel('Retrieval Count')
plt.ylabel('Click Count')
plt.show()