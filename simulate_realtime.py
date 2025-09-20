import pandas as pd
import random
import time
from datetime import datetime

DATA_PATH = "cyber_incidents_dataset.csv"

categories = ["Phishing", "Malware", "Ransomware", "DDoS", "Data Breach"]
severities = ["Low", "Medium", "High"]
locations = [
    "India", "USA", "UK", "Germany", "Canada", "Russia", "Japan", "China", "Australia", "Brazil"
]
sources = ["NewsAPI", "CERT-In", "AlienVault OTX", "Simulated Feed"]

def generate_random_incident():
    category = random.choice(categories)
    severity = random.choice(severities)
    location = random.choice(locations)
    source = random.choice(sources)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    title = f"{category} attack reported in {location}"
    description = f"A {severity.lower()} severity {category.lower()} incident affecting organizations in {location} was detected."
    return {
        "title": title,
        "description": description,
        "date": now,
        "source": source,
        "category": category,
        "severity": severity,
        "location": location
    }

def append_incident():
    incident = generate_random_incident()
    df = pd.DataFrame([incident])
    df.to_csv(DATA_PATH, mode='a', header=False, index=False)
    print(f"Appended: {incident}")

if __name__ == "__main__":
    print("Simulating real-time cyber incidents. Press Ctrl+C to stop.")
    while True:
        append_incident()
        time.sleep(60)  # Add a new incident every 60 seconds