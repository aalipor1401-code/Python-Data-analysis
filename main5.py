import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats

# خواندن فایل اکسل
df = pd.read_excel('cleaned_data.xlsx')

# محاسبه تعداد دفعات تکرار هر کوئری
query_counts = df['RawQuery'].value_counts()

# رسم نمودار QQ-plot
plt.figure(figsize=(8, 6))
stats.probplot(query_counts, dist="norm", plot=plt)
plt.title('QQ-plot of Query Repetition Counts')
plt.show()