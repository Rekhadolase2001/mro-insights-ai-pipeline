# etl.py
import pandas as pd
import os  # Added for directory creation if needed

# Ensure the data directory exists
os.makedirs("data", exist_ok=True)

try:
    # Modified to skip bad lines (e.g., line 7 with extra fields)
    # Adjust sep if the file uses tabs or another delimiter
    df = pd.read_csv("data/maintenance_data.csv", on_bad_lines='skip', sep=',', engine='python')
    print(f"Loaded {len(df)} rows from CSV (bad lines skipped).")
except FileNotFoundError:
    print("Error: 'data/maintenance_data.csv' not found. Check the file path.")
    exit(1)
except pd.errors.ParserError as e:
    print(f"CSV parsing error: {e}. Inspect the file for formatting issues.")
    exit(1)

# Simple cleaning
df.dropna(inplace=True)
print(f"After dropna: {len(df)} rows remaining.")

# Save cleaned data
df.to_csv("data/cleaned_data.csv", index=False)
print("ETL completed successfully. Cleaned data saved to 'data/cleaned_data.csv'")