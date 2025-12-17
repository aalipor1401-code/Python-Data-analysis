import pandas as pd
import numpy as np

# --- 1. Load Data (بارگذاری داده‌ها) ---
print("Loading data from CSV files...")
try:
    users_df = pd.read_csv('users.csv')
    content_df = pd.read_csv('content.csv')
    sessions_df = pd.read_csv('sessions.csv')
    print("All files loaded successfully.")

except FileNotFoundError as e:
    print(f"Error: {e}. Make sure the original CSV files are in the same directory as the script.")
    exit()

# --- 2. Clean Data (پاک‌سازی داده‌ها) ---
print("\n--- Starting Data Cleaning Process ---")

# Cleaning Users DataFrame
print("\nCleaning Users data...")
users_df['MembershipDate'] = pd.to_datetime(users_df['MembershipDate'])

# Cleaning Content DataFrame
print("Cleaning Content data...")
content_df['ReleaseDate'] = pd.to_datetime(content_df['ReleaseDate'])

# Cleaning Sessions DataFrame
print("Cleaning Sessions data...")
sessions_df['StartTime'] = pd.to_datetime(sessions_df['StartTime'])
sessions_df['EndTime'] = pd.to_datetime(sessions_df['EndTime'])

print("\nData type conversion completed.")

# Verifying Data Types
print("\n--- Verifying Data Types (info) after conversion ---")
users_df.info()
print("-" * 30)
content_df.info()
print("-" * 30)
sessions_df.info()

# Checking for Missing Values
print("\n--- Checking for Missing Values ---")
print("Missing values in Users:", users_df.isnull().sum().sum())
print("Missing values in Content:", content_df.isnull().sum().sum())
print("Missing values in Sessions:", sessions_df.isnull().sum().sum())

# Checking for Duplicate Rows
print("\n--- Checking for Duplicate Rows ---")
print(f"Duplicate rows in Users: {users_df.duplicated().sum()}")
print(f"Duplicate rows in Content: {content_df.duplicated().sum()}")
print(f"Duplicate rows in Sessions: {sessions_df.duplicated().sum()}")

print("\n--- Data Cleaning is Complete ---")

# --- 3. Save Cleaned Data (بخش جدید: ذخیره‌سازی داده‌های پاک‌سازی شده) ---
print("\n--- Saving the cleaned data to new CSV files... ---")

try:
    # تعریف نام فایل‌های جدید
    cleaned_users_file = 'users_cleaned.csv'
    cleaned_content_file = 'content_cleaned.csv'
    cleaned_sessions_file = 'sessions_cleaned.csv'

    # ذخیره هر دیتافریم در فایل CSV جدید
    users_df.to_csv(cleaned_users_file, index=False, encoding='utf-8-sig')
    print(f"Cleaned users data successfully saved to '{cleaned_users_file}'")

    content_df.to_csv(cleaned_content_file, index=False, encoding='utf-8-sig')
    print(f"Cleaned content data successfully saved to '{cleaned_content_file}'")

    sessions_df.to_csv(cleaned_sessions_file, index=False, encoding='utf-8-sig')
    print(f"Cleaned sessions data successfully saved to '{cleaned_sessions_file}'")

    print("\nAll cleaned files have been saved successfully.")

except Exception as e:
    print(f"An error occurred while saving the files: {e}")