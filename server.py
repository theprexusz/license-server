from flask import Flask, request, jsonify
import datetime

app = Flask(__name__)
@app.route("/")
def home():
    return "Servidor de licencias activo ✅"


licenses = {
    "ABC123": "2026-03-01"
}

@app.route("/verify", methods=["POST"])
def verify():
    data = request.json
    key = data.get("key")

    if key not in licenses:
        return jsonify({"status": "invalid"})

    expiration = datetime.datetime.strptime(
        licenses[key], "%Y-%m-%d"
    )

    if datetime.datetime.now() > expiration:
        return jsonify({"status": "expired"})

    return jsonify({"status": "valid"})

app.run(host="0.0.0.0", port=10000)
