import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# خواندن فایل اکسل
try:
    df = pd.read_excel('cleaned_data.xlsx')
except FileNotFoundError:
    print("فایل cleaned_data.xlsx پیدا نشد.")
    exit()

# محاسبه احتمال بازیابی
retrieval_counts = df['RawQuery'].value_counts()
total_retrievals = len(df)
retrieval_probabilities = retrieval_counts / total_retrievals

# محاسبه احتمال کلیک
click_counts = df.groupby('RawQuery')['ClickedResults_count'].sum()
total_clicks = df['ClickedResults_count'].sum()
click_probabilities = click_counts / total_clicks

# عادی‌سازی احتمال‌ها
scaler = MinMaxScaler()
normalized_retrieval_probabilities = scaler.fit_transform(retrieval_probabilities.values.reshape(-1, 1))
normalized_click_probabilities = scaler.fit_transform(click_probabilities.values.reshape(-1, 1))

# ایجاد DataFrame برای نمایش نتایج
results_df = pd.DataFrame({
    'Product': retrieval_probabilities.index,
    'Normalized_Retrieval_Probability': normalized_retrieval_probabilities.flatten(),
    'Normalized_Click_Probability': normalized_click_probabilities.flatten()
})

# شناسایی الگوها
high_retrieval_high_click = results_df[(results_df['Normalized_Retrieval_Probability'] > 0.8) & (results_df['Normalized_Click_Probability'] > 0.8)]
high_retrieval_low_click = results_df[(results_df['Normalized_Retrieval_Probability'] > 0.8) & (results_df['Normalized_Click_Probability'] < 0.2)]
low_retrieval_high_click = results_df[(results_df['Normalized_Retrieval_Probability'] < 0.2) & (results_df['Normalized_Click_Probability'] > 0.8)]
low_retrieval_low_click = results_df[(results_df['Normalized_Retrieval_Probability'] < 0.2) & (results_df['Normalized_Click_Probability'] < 0.2)]

# ذخیره خروجی در یک فایل اکسل جامع
try:
    with pd.ExcelWriter('product_patterns.xlsx') as writer:
        results_df.to_excel(writer, sheet_name='All_Products', index=False)
        high_retrieval_high_click.to_excel(writer, sheet_name='High_Retrieval_High_Click', index=False)
        high_retrieval_low_click.to_excel(writer, sheet_name='High_Retrieval_Low_Click', index=False)
        low_retrieval_high_click.to_excel(writer, sheet_name='Low_Retrieval_High_Click', index=False)
        low_retrieval_low_click.to_excel(writer, sheet_name='Low_Retrieval_Low_Click', index=False)
    print("خروجی در فایل product_patterns.xlsx ذخیره شد.")
except Exception as e:
    print(f"خطا در ذخیره فایل اکسل: {e}")