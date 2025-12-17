import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import arabic_reshaper
from bidi.algorithm import get_display

# --- بخش ۱: تنظیمات اولیه محیط ---
# تنظیم استایل و فونت برای تمام نمودارها
sns.set_theme(style="whitegrid", palette="viridis")
plt.rcParams['font.family'] = 'Tahoma'


# تابع کمکی برای آماده‌سازی متن فارسی جهت نمایش در نمودارها
def prepare_persian_text(text):
    """این تابع متن فارسی را برای نمایش صحیح در مت‌پلات‌لیب آماده می‌کند."""
    reshaped_text = arabic_reshaper.reshape(text)
    return get_display(reshaped_text)


# --- بخش ۲: خواندن داده‌ها از فایل اکسل نهایی ---
print("--- Loading all metrics from 'additional_metrics_results.xlsx'... ---")
excel_file_path = 'additional_metrics_results.xlsx'
try:
    # خواندن هر شیت به عنوان یک دیتافریم مجزا
    mau_df = pd.read_excel(excel_file_path, sheet_name='1_Monthly_Active_Users')
    avg_watch_time_df = pd.read_excel(excel_file_path, sheet_name='2_Avg_Watch_Time_Per_Content')
    retention_matrix = pd.read_excel(excel_file_path, sheet_name='3_Retention_Matrix_Perc', index_col=0)
    genre_popularity_df = pd.read_excel(excel_file_path, sheet_name='4_Genre_Popularity')
    hourly_usage_df = pd.read_excel(excel_file_path, sheet_name='6_Hourly_Usage_Pattern')
    engagement_df = pd.read_excel(excel_file_path, sheet_name='7_Engagement_by_Account')
    consumption_age_df = pd.read_excel(excel_file_path, sheet_name='8_Consumption_by_Age')
    geo_df = pd.read_excel(excel_file_path, sheet_name='9_Geographical_Analysis')
    stickiness_df = pd.read_excel(excel_file_path, sheet_name='10_User_Stickiness_Detail')

    # مورد خاص: خواندن داده خام سشن‌ها فقط برای رسم نمودار توزیع
    sessions_df = pd.read_csv('sessions_cleaned.csv')
    sessions_df['WatchDurationMinutes'] = sessions_df['WatchDurationSeconds'] / 60

    print("All metric data loaded successfully.")
except FileNotFoundError:
    print(f"Error: The file '{excel_file_path}' or 'sessions_cleaned.csv' was not found.")
    print("Please make sure these files are in the same directory as the script.")
    exit()

# --- بخش ۳: ایجاد و ذخیره تمام ۱۰ نمودار ---

# نمودار ۱: کاربران فعال ماهانه (Line Chart)
plt.figure(figsize=(12, 6))
sns.lineplot(x='SessionMonth', y='ActiveUsers', data=mau_df, marker='o', linestyle='-')
plt.title(prepare_persian_text('کاربران فعال ماهانه (MAU)'))
plt.xlabel(prepare_persian_text('ماه'))
plt.ylabel(prepare_persian_text('تعداد کاربران فعال'))
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('01_monthly_active_users.png')
plt.show()

# نمودار ۲: ده محتوای برتر بر اساس بازدید (Horizontal Bar Chart)
top_10_content = avg_watch_time_df.head(10).copy()
top_10_content['Title_Farsi'] = top_10_content['Title'].apply(prepare_persian_text)
plt.figure(figsize=(12, 8))
sns.barplot(x='TotalViews', y='Title_Farsi', data=top_10_content, hue='Title_Farsi', legend=False, palette='plasma')
plt.title(prepare_persian_text('۱۰ محتوای برتر بر اساس تعداد بازدید'))
plt.xlabel(prepare_persian_text('تعداد کل بازدیدها'))
plt.ylabel(prepare_persian_text('عنوان محتوا'))
plt.tight_layout()
plt.savefig('02_top_10_content.png')
plt.show()

# نمودار ۳: ماتریس نگهداری کاربر (Heatmap)
plt.figure(figsize=(14, 8))
sns.heatmap(retention_matrix, annot=True, fmt='.0%', cmap='Blues', cbar=True)
plt.title(prepare_persian_text('ماتریس نگهداری کاربر (%)'))
plt.xlabel(prepare_persian_text('تعداد ماه‌های گذشته از ثبت‌نام'))
plt.ylabel(prepare_persian_text('گروه ثبت‌نام'))
plt.tight_layout()
plt.savefig('03_retention_heatmap.png')
plt.show()

# نمودار ۴: محبوبیت ژانر (Bar Chart)
genre_popularity_df['Genre_Farsi'] = genre_popularity_df['Genre'].apply(prepare_persian_text)
plt.figure(figsize=(12, 7))
sns.barplot(x='TotalViews', y='Genre_Farsi', data=genre_popularity_df, hue='Genre_Farsi', legend=False,
            palette='rocket')
plt.title(prepare_persian_text('محبوبیت ژانرها بر اساس تعداد بازدید'))
plt.xlabel(prepare_persian_text('تعداد کل بازدیدها'))
plt.ylabel(prepare_persian_text('ژانر'))
plt.tight_layout()
plt.savefig('04_genre_popularity.png')
plt.show()

# نمودار ۵: توزیع مدت زمان سشن (Histogram)
plt.figure(figsize=(12, 6))
sns.histplot(sessions_df[sessions_df['WatchDurationMinutes'] <= 180]['WatchDurationMinutes'], kde=True, bins=50,
             color='darkcyan')
plt.title(prepare_persian_text('توزیع مدت زمان سشن‌ها'))
plt.xlabel(prepare_persian_text('مدت زمان تماشا (دقیقه)'))
plt.ylabel(prepare_persian_text('تعداد سشن‌ها'))
plt.tight_layout()
plt.savefig('05_session_duration_distribution.png')
plt.show()

# نمودار ۶: الگوی استفاده بر اساس ساعت شبانه‌روز (Line Chart)
plt.figure(figsize=(12, 6))
sns.lineplot(x='StartHour', y='SessionCount', data=hourly_usage_df, marker='o', color='purple')
plt.title(prepare_persian_text('الگوی استفاده کاربران بر اساس ساعت شبانه‌روز'))
plt.xlabel(prepare_persian_text('ساعت شبانه‌روز (0-23)'))
plt.ylabel(prepare_persian_text('تعداد کل سشن‌ها'))
plt.xticks(ticks=range(0, 24))
plt.grid(True, which='both', linestyle='--', linewidth=0.5)
plt.tight_layout()
plt.savefig('06_hourly_usage_pattern.png')
plt.show()

# نمودار ۷: میزان درگیری کاربر بر اساس نوع اکانت (Bar Chart)
plt.figure(figsize=(10, 6))
sns.barplot(x='AccountType', y='AvgHoursPerUser', data=engagement_df, palette='magma', hue='AccountType', legend=False)
plt.title(prepare_persian_text('میانگین ساعت تماشای هر کاربر بر اساس نوع اکانت'))
plt.xlabel(prepare_persian_text('نوع اکانت'))
plt.ylabel(prepare_persian_text('میانگین ساعت تماشا'))
plt.tight_layout()
plt.savefig('07_engagement_by_account.png')
plt.show()

# نمودار ۸: تحلیل مصرف محتوا بر اساس قدمت (Pie Chart)
plt.figure(figsize=(10, 7))
plt.pie(consumption_age_df['TotalViews'],
        labels=[prepare_persian_text(label) for label in consumption_age_df['ContentAgeCategory']], autopct='%1.1f%%',
        startangle=140, colors=sns.color_palette('YlOrRd'))
plt.title(prepare_persian_text('درصد بازدید محتوا بر اساس قدمت'))
plt.tight_layout()
plt.savefig('08_consumption_by_age.png')
plt.show()

# نمودار ۹: مجموع ساعت تماشا بر اساس قاره (Horizontal Bar Chart)
geo_df['Continent_Farsi'] = geo_df['Continent'].apply(prepare_persian_text)
plt.figure(figsize=(12, 6))
sns.barplot(x='TotalWatchHours', y='Continent_Farsi', data=geo_df, palette='cubehelix', hue='Continent_Farsi',
            legend=False)
plt.title(prepare_persian_text('مجموع ساعت تماشا بر اساس قاره'))
plt.xlabel(prepare_persian_text('مجموع ساعت تماشا'))
plt.ylabel(prepare_persian_text('قاره'))
plt.tight_layout()
plt.savefig('09_geographical_analysis.png')
plt.show()

# نمودار ۱۰: توزیع چسبندگی کاربران (Histogram)
plt.figure(figsize=(12, 6))
sns.histplot(stickiness_df[stickiness_df['AvgDaysBetweenSessions'] < 30]['AvgDaysBetweenSessions'], kde=True, bins=30,
             color='teal')
plt.title(prepare_persian_text('توزیع میانگین روزهای بین دو سشن (چسبندگی کاربر)'))
plt.xlabel(prepare_persian_text('میانگین روزهای بین دو سشن'))
plt.ylabel(prepare_persian_text('تعداد کاربران'))
plt.tight_layout()
plt.savefig('10_user_stickiness_distribution.png')
plt.show()

print("\nAll 10 visualizations have been created and saved as PNG files.")