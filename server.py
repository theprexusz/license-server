from flask import Flask, request, jsonify
from datetime import datetime, timedelta

app = Flask(__name__)

# Base de datos falsa (temporal)
licencias = {
    "ABC123": {
        "activo": True,
        "expira": datetime.now() + timedelta(days=30),
        "dispositivo": None
    }
}

@app.route("/verificar", methods=["POST"])
def verificar():
    data = request.json
    key = data.get("licencia")
    device = data.get("dispositivo")

    if key not in licencias:
        return jsonify({"ok": False})

    lic = licencias[key]

    if datetime.now() > lic["expira"]:
        return jsonify({"ok": False})

    if lic["dispositivo"] is None:
        lic["dispositivo"] = device

    if lic["dispositivo"] != device:
        return jsonify({"ok": False})

    return jsonify({"ok": True})

app.run(port=5000)
