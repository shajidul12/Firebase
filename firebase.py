import requests
import time
from flask import Flask
from threading import Thread

# Firebase Realtime Database URLs
SOURCE_URL = "https://deposit-to-unlock-bye-jeet-default-rtdb.firebaseio.com/.json"
DEST_URL   = "https://dsfgrghtr-default-rtdb.firebaseio.com/.json"

def fetch_source_data():
    try:
        res = requests.get(SOURCE_URL)
        if res.status_code == 200:
            return res.json() or {}
        else:
            print("Source fetch error:", res.status_code, res.text)
            return {}
    except Exception as e:
        print("Source error:", e)
        return {}

def push_to_destination(data):
    try:
        res = requests.patch(DEST_URL, json=data)  # use .put() if you want to replace instead of merge
        if res.status_code == 200:
            print("✅ Data synced to destination")
        else:
            print("Destination error:", res.status_code, res.text)
    except Exception as e:
        print("Destination push error:", e)

def backup_loop():
    while True:
        print("Fetching from source...")
        data = fetch_source_data()

        if data:
            print("Pushing to destination...")
            push_to_destination(data)

        time.sleep(60)  # 1 min delay

# --- Flask server for uptime robot ---
app = Flask('')

@app.route('/')
def home():
    return "Firebase Backup Running ✅"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# Start
keep_alive()
backup_loop()
