import pandas as pd
import datetime

# Load dataset
df = pd.read_csv("cyber_incidents_dataset.csv")

# Clean column names (remove spaces, make lowercase)
df.columns = df.columns.str.strip().str.lower()

# Ensure 'date' column exists
if 'date' not in df.columns:
    raise KeyError("No 'date' column found. Available columns: " + str(df.columns))

# Convert 'date' column to datetime
df['date'] = pd.to_datetime(df['date'], errors='coerce')

# Drop rows with invalid dates
df = df.dropna(subset=['date'])

# Filter India-specific incidents
india_cases = df[df['location'].str.contains("India", case=False, na=False)]

# Function: get incidents in last 24 hours
def get_latest_cases(dataframe, hours=24):
    now = datetime.datetime.now()
    cutoff = now - datetime.timedelta(hours=hours)
    return dataframe[dataframe['date'] >= cutoff]

# Apply filter
latest_india_cases = get_latest_cases(india_cases, hours=24)

# Display results
print(f"Total India-specific incidents in last 24 hours: {len(latest_india_cases)}")
print(latest_india_cases.head())

# Save filtered dataset
latest_india_cases.to_csv("latest_india_incidents.csv", index=False)
