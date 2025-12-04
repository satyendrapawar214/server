from flask import Flask, request, jsonify, send_from_directory
import time, os

app = Flask(__name__)

latest_data = {
    "sensor": None,
    "lat": None,
    "lon": None,
    "time": None
}

@app.route("/")
def dashboard():
    return send_from_directory('.', 'dashboard.html')

@app.route("/latest")
def latest():
    return latest_data

@app.route("/sensor", methods=["POST"])
def sensor():
    data = request.get_json()
    latest_data.update({
        "sensor": data.get("sensor"),
        "lat": data.get("lat"),
        "lon": data.get("lon"),
        "time": time.strftime("%Y-%m-%d %H:%M:%S")
    })
    return {"status": "updated", "received": latest_data}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
