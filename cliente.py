import requests
import uuid

device_id = str(uuid.getnode())

respuesta = requests.post(
    "http://127.0.0.1:5000/verificar",
    json={
        "licencia": "ABC123",
        "dispositivo": device_id
    }
)

if respuesta.json()["ok"]:
    print("Licencia válida ✅")
else:
    print("Licencia inválida ❌")
