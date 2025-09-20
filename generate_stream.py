# generate_stream.py
import random
import pandas as pd
import datetime

categories = ["Phishing", "Ransomware", "DDoS", "Data Breach", "Malware"]
severities = ["Low", "Medium", "High"]
sources = ["CERT-In", "AlienVault OTX", "NewsAPI", "Simulated Feed"]
countries = ["USA","China","Russia","UK","Germany","Australia","Japan","Brazil","Canada"]
indian_states = [
    "Andhra Pradesh","Arunachal Pradesh","Assam","Bihar","Chhattisgarh","Goa","Gujarat","Haryana",
    "Himachal Pradesh","Jharkhand","Karnataka","Kerala","Madhya Pradesh","Maharashtra","Manipur",
    "Meghalaya","Mizoram","Nagaland","Odisha","Punjab","Rajasthan","Sikkim","Tamil Nadu","Telangana",
    "Tripura","Uttar Pradesh","Uttarakhand","West Bengal","Delhi"
]

locations = countries + indian_states

def random_timestamp_within(hours_back=48):
    now = datetime.datetime.now()
    delta = datetime.timedelta(seconds=random.randint(0, hours_back * 3600))
    ts = now - delta
    return ts.strftime("%Y-%m-%d %H:%M:%S")

def generate(n=500, out_file="stream.csv"):
    rows = []
    for i in range(n):
        loc = random.choice(locations)
        category = random.choice(categories)
        severity = random.choice(severities)
        title = f"{category} incident reported in {loc}"
        description = f"A {severity.lower()} severity {category.lower()} incident affecting organizations in {loc} was detected. Observed indicators: ip=192.0.{random.randint(0,255)}.{random.randint(1,254)}"
        date = random_timestamp_within(48)
        source = random.choice(sources)
        rows.append([title, description, date, source, category, severity, loc])
    df = pd.DataFrame(rows, columns=["title","description","date","source","category","severity","location"])
    df.to_csv(out_file, index=False)
    print(f"Generated {n} rows to {out_file}")

if __name__ == "__main__":
    generate(500, "stream.csv")
