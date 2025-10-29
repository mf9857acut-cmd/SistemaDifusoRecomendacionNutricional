import requests
import json

# URL del endpoint Flask
URL = "http://127.0.0.1:5000/api/recomendacion"

# Datos de prueba
payload = {
    "edad": 28,
    "peso": 50,
    "altura": 1.75,
    "sexo": "M"
}

try:
    # Realizar la solicitud POST
    response = requests.post(URL, json=payload)

    # Mostrar resultados
    print("Código de estado:", response.status_code)

    if response.status_code == 200:
        data = response.json()
        print(json.dumps(data, indent=4, ensure_ascii=False))
    else:
        print("Error en la respuesta:", response.text)

except requests.exceptions.RequestException as e:
    print("❌ Error al conectar con el servidor:", e)
