from flask import Flask, jsonify, send_from_directory
import datetime, random, time, threading

app = Flask(__name__, static_folder='static')

# Data stores
processed_incidents = []
aggregates = {"by_state": {}, "by_category": {}}

# Options
categories = ["Phishing", "Ransomware", "DDoS", "Data Breach", "Malware"]
severities = ["Low", "Medium", "High"]
sources = ["CERT-In", "AlienVault OTX", "NewsAPI", "Simulated Feed"]
indian_states = [
    "Odisha","Delhi","Rajasthan","Chhattisgarh","Andhra Pradesh","Mizoram",
    "Karnataka","Tamil Nadu","Maharashtra","Kerala","Uttar Pradesh","West Bengal"
]

# 🔹 Generate a random cyber incident
def generate_random_incident():
    state = random.choice(indian_states)
    category = random.choice(categories)
    severity = random.choice(severities)
    source = random.choice(sources)
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    title = f"{category} incident reported in {state}"
    description = f"A {severity} severity {category} case in {state} was detected."
    return {
        "title": title,
        "description": description,
        "date": now,
        "source": source,
        "category": category,
        "severity": severity,
        "location": state
    }

# 🔹 Background generator thread
def start_generator():
    def run():
        while True:
            incident = generate_random_incident()
            processed_incidents.append(incident)

            # update aggregates
            state = incident["location"]
            cat = incident["category"]
            aggregates["by_state"][state] = aggregates["by_state"].get(state, 0) + 1
            aggregates["by_category"][cat] = aggregates["by_category"].get(cat, 0) + 1

            print(f"[{incident['date']}] New incident: {incident['title']}")
            time.sleep(5)  # every 5 seconds

    t = threading.Thread(target=run, daemon=True)
    t.start()

# 🔹 API Endpoints
@app.route("/stats")
def get_stats():
    return jsonify({
        "total_india_incidents": len(processed_incidents),
        "aggregates": aggregates
    })

@app.route("/incidents")
def get_incidents():
    return jsonify(processed_incidents[-50:][::-1])  # last 50

@app.route("/")
def index():
    return send_from_directory('static', 'index.html')

@app.route("/static/<path:path>")
def send_static(path):
    return send_from_directory('static', path)

if __name__ == "__main__":
    start_generator()   # ✅ Start thread manually
    app.run(debug=True)
