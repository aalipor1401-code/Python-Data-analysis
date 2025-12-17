import pandas as pd
import numpy as np
import datetime

# --- 1. تنظیمات اصلی ---
# شما می‌توانید این مقادیر را به دلخواه تغییر دهید
START_DATE = "2020-01-01"
NUM_YEARS = 5
NUM_STATIONS = 5  # تعداد ایستگاه‌های شمارشگر ترافیک

# محاسبه تاریخ پایان
end_date = pd.to_datetime(START_DATE) + pd.DateOffset(years=NUM_YEARS)
date_range = pd.date_range(start=START_DATE, end=end_date, freq='D')

print(f"در حال تولید داده از {START_DATE} تا {end_date.strftime('%Y-%m-%d')}...")

# --- 2. تولید داده‌های تعطیلات ---
# لیست تعطیلات مهم آمریکا
holidays_list = [
    (1, 1, "New Year's Day"),
    (7, 4, "Independence Day"),
    (12, 25, "Christmas Day"),
]
# پیدا کردن روز شکرگزاری (چهارمین پنجشنبه نوامبر)
thanksgivings = [d for d in date_range if d.month == 11 and d.weekday() == 3 and 22 <= d.day <= 28]

holidays_df = pd.DataFrame(columns=['date', 'holiday_name'])
for year in range(date_range.min().year, date_range.max().year + 1):
    for month, day, name in holidays_list:
        holidays_df.loc[len(holidays_df)] = [pd.to_datetime(f"{year}-{month}-{day}"), name]

for tg in thanksgivings:
    holidays_df.loc[len(holidays_df)] = [tg, "Thanksgiving Day"]

holidays_df['date'] = pd.to_datetime(holidays_df['date'])
print(f"تعداد {len(holidays_df)} رکورد تعطیلات تولید شد.")

# --- 3. تولید داده‌های آب و هوا (روزانه) ---
days = len(date_range)
# شبیه‌سازی دمای فصلی با یک موج سینوسی
day_of_year = date_range.dayofyear
seasonal_temp_effect = -np.cos(
    2 * np.pi * day_of_year / 365.25) * 25 + 45  # میانگین دما 45 درجه فارنهایت با نوسان 25+/-

max_temps = seasonal_temp_effect + np.random.uniform(-5, 5, days)
min_temps = max_temps - np.random.uniform(10, 20, days)

# شبیه‌سازی بارش
precipitation = np.random.exponential(0.05, days) * (np.random.rand(days) < 0.1)  # بارش کم و پراکنده
precipitation[date_range.month.isin([6, 7, 8])] *= 1.5  # بارش بیشتر در تابستان

# شبیه‌سازی برف (فقط در ماه‌های سرد)
snow = np.random.exponential(0.2, days) * (np.random.rand(days) < 0.05)
snow[~date_range.month.isin([1, 2, 3, 11, 12])] = 0  # بدون برف در ماه‌های گرم

weather_df = pd.DataFrame({
    'date': date_range,
    'max_temp_f': max_temps.round(1),
    'min_temp_f': min_temps.round(1),
    'precipitation_in': precipitation.round(2),
    'snow_in': snow.round(2)
})
print(f"تعداد {len(weather_df)} رکورد آب و هوا تولید شد.")

# --- 4. تولید داده‌های ترافیک (ساعتی) ---
# این بخش بیشترین رکورد را تولید خواهد کرد
traffic_records = []
all_dates = weather_df['date']
holiday_dates = holidays_df['date']

for station_id in range(1, NUM_STATIONS + 1):
    # هر ایستگاه یک حجم پایه ترافیک دارد
    base_station_volume = 500 + (station_id * 150)

    for date in all_dates:
        is_weekend = date.weekday() >= 5  # شنبه (5) یا یکشنبه (6)
        is_holiday = date in holiday_dates.values

        for hour in range(24):
            # شبیه‌سازی ترافیک ساعتی
            hourly_factor = np.sin((hour - 8) * np.pi / 12) * 0.5 + 0.5  # الگوی سینوسی روزانه

            # اعمال الگوی ساعات اوج در روزهای کاری
            if not is_weekend and not is_holiday:
                if 7 <= hour <= 9 or 16 <= hour <= 18:
                    hourly_factor *= 1.8  # افزایش 80% در ساعات اوج
                else:
                    hourly_factor *= 0.9
            else:  # کاهش ترافیک در آخر هفته‌ها و تعطیلات
                hourly_factor *= 0.7

            # اعمال نویز برای واقع‌گرایی
            random_noise = np.random.uniform(0.85, 1.15)
            volume = int(base_station_volume * hourly_factor * random_noise)

            # کاهش شدید ترافیک در ساعات نیمه شب
            if 0 <= hour <= 5:
                volume *= 0.2

            traffic_records.append([station_id, date, hour, max(20, volume)])

traffic_df = pd.DataFrame(traffic_records, columns=['station_id', 'date', 'hour', 'volume'])
print(f"تعداد {len(traffic_df)} رکورد ترافیک تولید شد.")

# --- 5. ذخیره فایل‌ها ---
traffic_df.to_csv('traffic_data_large.csv', index=False)
weather_df.to_csv('weather_data_large.csv', index=False)
holidays_df.to_csv('holidays_large.csv', index=False)

print("\nعملیات با موفقیت انجام شد!")
print("سه فایل CSV در مسیر فعلی شما ایجاد شد:")
print("- traffic_data_large.csv")
print("- weather_data_large.csv")
print("- holidays_large.csv")