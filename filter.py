import pandas as pd

# Load dataset
df = pd.read_csv("cyber_incidents_dataset.csv")

# Filter only India-specific incidents
india_cases = df[df['location'].str.contains("India", case=False, na=False)]

# Save filtered data
india_cases.to_csv("india_cyber_incidents.csv", index=False)

print(f"Total India-specific incidents: {len(india_cases)}")
print(india_cases.head())
