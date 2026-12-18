import os
from flask import Flask, jsonify

app = Flask(__name__)

VERSION = "0.2.0"

@app.route("/health")
def health():
    return jsonify(status="ok", version=VERSION)

@app.route("/seats")
def seats():
    if os.getenv("FEATURE_FLOOR", "false").lower() == "true":
        return jsonify(seats=[
            {"id": "A01", "floor": 1},
            {"id": "A02", "floor": 1},
            {"id": "B01", "floor": 2},
            {"id": "B02", "floor": 2}
        ])
    return jsonify(seats=["A01", "A02", "B01", "B02"])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
