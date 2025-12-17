import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

# Initialize Faker for generating random data
fake = Faker()

# Define the number of records
num_records = 15000

# --- 1. Generate and Save Users Data ---
print(f"Generating {num_records} user records...")
users_data = []
for i in range(1, num_records + 1):
    users_data.append({
        'UserID': i,
        'MembershipDate': fake.date_between(start_date='-5y', end_date='today'),
        'AccountType': random.choice(['Basic', 'Premium', 'Family']),
        'Continent': random.choice(['Asia', 'Europe', 'North America', 'South America', 'Africa', 'Oceania'])
    })

users_df = pd.DataFrame(users_data)
# --- خط زیر دیتافریم کاربران را در فایلی به نام users.csv ذخیره می‌کند ---
users_df.to_csv('users.csv', index=False, encoding='utf-8-sig')
print("users.csv generated and saved successfully.")

# --- 2. Generate and Save Content Data ---
print(f"Generating {num_records} content records...")
content_data = []
genres = ['Drama', 'Comedy', 'Action', 'Thriller', 'Sci-Fi', 'Horror', 'Romance', 'Documentary']
for i in range(1, num_records + 1):
    content_data.append({
        'ContentID': i,
        'Title': fake.catch_phrase(),
        'Genre': random.choice(genres),
        'ReleaseDate': fake.date_between(start_date='-10y', end_date='today'),
        'DurationMinutes': random.randint(20, 180)
    })

content_df = pd.DataFrame(content_data)
# --- خط زیر دیتافریم محتوا را در فایلی به نام content.csv ذخیره می‌کند ---
content_df.to_csv('content.csv', index=False, encoding='utf-8-sig')
print("content.csv generated and saved successfully.")

# --- 3. Generate and Save Sessions Data ---
print(f"Generating {num_records} session records...")
sessions_data = []
for i in range(1, num_records + 5000):
    user_id = random.randint(1, num_records)
    content_id = random.randint(1, num_records)

    start_time = fake.date_time_between(start_date='-2y', end_date='now')
    content_duration = content_df.loc[content_df['ContentID'] == content_id, 'DurationMinutes'].iloc[0]
    watch_duration_seconds = random.randint(60, content_duration * 60)
    end_time = start_time + timedelta(seconds=watch_duration_seconds)

    sessions_data.append({
        'SessionID': i,
        'UserID': user_id,
        'ContentID': content_id,
        'StartTime': start_time,
        'EndTime': end_time,
        'WatchDurationSeconds': watch_duration_seconds
    })
    if len(sessions_data) >= num_records:
        break

sessions_df = pd.DataFrame(sessions_data)
final_sessions_df = sessions_df.head(num_records)
# --- خط زیر دیتافریم سشن‌ها را در فایلی به نام sessions.csv ذخیره می‌کند ---
final_sessions_df.to_csv('sessions.csv', index=False, encoding='utf-8-sig')
print(f"sessions.csv with {len(final_sessions_df)} records generated and saved successfully.")

print("\nAll three files have been saved in the same directory as the script.")