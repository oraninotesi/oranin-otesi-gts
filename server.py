import os
import requests
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="static")
API_KEY = os.getenv("APIFOOTBALL_KEY", "").strip()
BASE = "https://v3.football.api-sports.io"
HEADERS = {"x-apisports-key": API_KEY}

def api_get(path, params=None):
    if not API_KEY:
        return {"error": "APIFOOTBALL_KEY is not configured. Add your API key to the environment."}, 400
    try:
        r = requests.get(BASE + path, headers=HEADERS, params=params or {}, timeout=20)
        r.raise_for_status()
        data = r.json()
        if data.get("errors"):
            return {"error": data["errors"]}, 502
        return data, 200
    except requests.RequestException as e:
        return {"error": f"Provider request failed: {e}"}, 502

@app.get("/")
def home():
    return send_from_directory("static", "index.html")

@app.get("/api/live")
def live():
    data, status = api_get("/fixtures", {"live": "all"})
    return jsonify(data), status

@app.get("/api/statistics/<int:fixture_id>")
def statistics(fixture_id):
    data, status = api_get("/fixtures/statistics", {"fixture": fixture_id})
    return jsonify(data), status

@app.get("/api/health")
def health():
    return jsonify({"ready": bool(API_KEY), "provider": "API-Football"})

if __name__ == "__main__":
app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5050")), debug=False)
