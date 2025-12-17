import pandas as pd
import numpy as np

# --- 1. Load Cleaned Data ---
print("--- Loading Cleaned Data ---")
try:
    users_df = pd.read_csv('users_cleaned.csv', parse_dates=['MembershipDate'])
    content_df = pd.read_csv('content_cleaned.csv', parse_dates=['ReleaseDate'])
    sessions_df = pd.read_csv('sessions_cleaned.csv', parse_dates=['StartTime', 'EndTime'])
    print("Cleaned files loaded successfully.")
except FileNotFoundError as e:
    print(f"Error: {e}. Make sure the cleaned CSV files are in the same directory.")
    exit()

# --- 2. Merge DataFrames for Comprehensive Analysis ---
print("\n--- Merging DataFrames for a unified view ---")
merged_df = pd.merge(sessions_df, users_df, on='UserID', how='left')
merged_df = pd.merge(merged_df, content_df, on='ContentID', how='left')
print("DataFrames merged successfully.")

# --- 3. Calculate All 10 Metrics ---
print("\n--- Starting calculation of all 10 metrics... ---")

# == متریک‌های اصلی پروژه ==

# متریک ۱: کاربران فعال ماهانه (MAU)
merged_df['SessionMonth'] = merged_df['StartTime'].dt.to_period('M')
monthly_active_users = merged_df.groupby('SessionMonth')['UserID'].nunique().to_frame(name='ActiveUsers')

# متریک ۲: میانگین زمان تماشا به ازای هر محتوا
avg_watch_time = merged_df.groupby(['ContentID', 'Title'])['WatchDurationSeconds'].agg(['mean', 'count', 'sum']).rename(
    columns={'mean': 'AvgWatchSeconds', 'count': 'TotalViews', 'sum': 'TotalWatchSeconds'}
).sort_values(by='TotalViews', ascending=False)

# متریک ۳: نرخ ریزش مبتنی بر گروه (Cohort)
merged_df['MembershipMonth'] = merged_df['MembershipDate'].dt.to_period('M')
month_diff = (merged_df['SessionMonth'].dt.year - merged_df['MembershipMonth'].dt.year) * 12 + \
             (merged_df['SessionMonth'].dt.month - merged_df['MembershipMonth'].dt.month)
merged_df['CohortIndex'] = month_diff
cohort_data = merged_df.groupby(['MembershipMonth', 'CohortIndex'])['UserID'].nunique().reset_index()
cohort_pivot = cohort_data.pivot_table(index='MembershipMonth', columns='CohortIndex', values='UserID')
cohort_size = cohort_pivot.iloc[:, 0]
retention_matrix = cohort_pivot.divide(cohort_size, axis=0)
churn_matrix = 1 - retention_matrix

# متریک ۴: محبوبیت ژانر
genre_popularity = merged_df.groupby('Genre').agg(
    TotalViews=('SessionID', 'count'),
    TotalWatchHours=('WatchDurationSeconds', lambda x: (x.sum() / 3600)),
    UniqueViewers=('UserID', 'nunique')
).sort_values(by='TotalViews', ascending=False)

# متریک ۵: توزیع مدت زمان هر سشن
sessions_df['WatchDurationMinutes'] = sessions_df['WatchDurationSeconds'] / 60
session_duration_dist = sessions_df['WatchDurationMinutes'].describe().to_frame(name='DistributionValues')

# متریک ۶: الگوی استفاده بر اساس ساعت شبانه روز
sessions_df['StartHour'] = sessions_df['StartTime'].dt.hour
hourly_usage = sessions_df.groupby('StartHour')['SessionID'].count().to_frame(name='SessionCount')

# == ۴ متریک جدید پیشنهادی ==

# متریک ۷: میزان درگیری کاربر بر اساس نوع اکانت
engagement_by_account = merged_df.groupby('AccountType').agg(
    TotalUsers=('UserID', 'nunique'),
    TotalWatchHours=('WatchDurationSeconds', lambda x: x.sum() / 3600)
).reset_index()
engagement_by_account['AvgHoursPerUser'] = engagement_by_account['TotalWatchHours'] / engagement_by_account[
    'TotalUsers']

# متریک ۸: تحلیل مصرف محتوا بر اساس قدمت آن
merged_df['ContentAgeDays'] = (merged_df['StartTime'] - merged_df['ReleaseDate']).dt.days
bins = [-np.inf, 30, 365, np.inf]
labels = ['New Release (0-30 days)', 'Recent (1-12 months)', 'Archive (>1 year)']
merged_df['ContentAgeCategory'] = pd.cut(merged_df['ContentAgeDays'], bins=bins, labels=labels)
consumption_by_age = merged_df['ContentAgeCategory'].value_counts().reset_index()
consumption_by_age.columns = ['ContentAgeCategory', 'TotalViews']

# متریک ۹: تحلیل جغرافیایی کاربران
geo_analysis = merged_df.groupby('Continent').agg(
    TotalUsers=('UserID', 'nunique'),
    TotalWatchHours=('WatchDurationSeconds', lambda x: x.sum() / 3600)
).sort_values('TotalWatchHours', ascending=False).reset_index()

# متریک ۱۰: چسبندگی کاربر (میانگین روزهای بین دو سشن)
sessions_df_sorted = sessions_df.sort_values(['UserID', 'StartTime'])
time_diffs = sessions_df_sorted.groupby('UserID')['StartTime'].diff().dt.total_seconds() / (24 * 3600)
avg_days_between_sessions = time_diffs.groupby(sessions_df_sorted['UserID']).mean().reset_index()
avg_days_between_sessions.columns = ['UserID', 'AvgDaysBetweenSessions']

print("\nCalculation of all 10 metrics is complete.")

# --- 4. Save All 10 Metrics to a Single Excel File ---
print(f"\n--- Saving all 10 metrics to 'additional_metrics_results.xlsx'... ---")
output_filename = 'additional_metrics_results.xlsx'
try:
    with pd.ExcelWriter(output_filename, engine='openpyxl') as writer:
        # ذخیره ۶ متریک اصلی
        monthly_active_users.to_excel(writer, sheet_name='1_Monthly_Active_Users')
        avg_watch_time.to_excel(writer, sheet_name='2_Avg_Watch_Time_Per_Content')
        retention_matrix.to_excel(writer, sheet_name='3_Retention_Matrix_Perc')
        churn_matrix.to_excel(writer, sheet_name='3_Churn_Matrix_Perc')
        genre_popularity.to_excel(writer, sheet_name='4_Genre_Popularity')
        session_duration_dist.to_excel(writer, sheet_name='5_Session_Duration_Dist')
        hourly_usage.to_excel(writer, sheet_name='6_Hourly_Usage_Pattern')

        # ذخیره ۴ متریک جدید
        engagement_by_account.to_excel(writer, sheet_name='7_Engagement_by_Account', index=False)
        consumption_by_age.to_excel(writer, sheet_name='8_Consumption_by_Age', index=False)
        geo_analysis.to_excel(writer, sheet_name='9_Geographical_Analysis', index=False)
        avg_days_between_sessions.to_excel(writer, sheet_name='10_User_Stickiness_Detail', index=False)

    print(f"\nSuccessfully saved all metrics to '{output_filename}'")
    print("Each metric is saved in a separate sheet inside the Excel file.")

except Exception as e:
    print(f"\nAn error occurred while saving to Excel: {e}")
print("Please make sure you have the 'openpyxl' library installed (pip install openpyxl).")