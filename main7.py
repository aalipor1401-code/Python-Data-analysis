import pandas as pd

# خواندن فایل اکسل
df = pd.read_excel('cleaned_data.xlsx')

# محاسبه تعداد بازیابی‌ها برای هر محصول
retrieval_counts = df['RawQuery'].value_counts()

# محاسبه تعداد کلیک‌ها برای هر محصول
click_counts = df.groupby('RawQuery')['ClickedResults_count'].sum()

# محاسبه بیشترین دسته بندی بازیابی شده در هر کوئری (در صورت وجود اطلاعات دسته بندی)
if 'Category' in df.columns:
    most_retrieved_category = df.groupby('RawQuery')['Category'].apply(lambda x: x.value_counts().index[0])
    results_df = pd.DataFrame({
        'Retrieval_Count': retrieval_counts,
        'Click_Count': click_counts,
        'Most_Retrieved_Category': most_retrieved_category
    })
else:
    results_df = pd.DataFrame({
        'Retrieval_Count': retrieval_counts,
        'Click_Count': click_counts
    })

# ذخیره نتایج در فایل اکسل
results_df.to_excel('extracted_features.xlsx', index=True)