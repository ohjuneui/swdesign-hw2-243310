from flask import Flask, jsonify

app = Flask(__name__)

VERSION = "0.1.0"

@app.route("/health")
def health():
    return jsonify(status="ok", version=VERSION)

@app.route("/seats")
def seats():
    return jsonify(seats=["A01", "A02", "B01", "B02"])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
