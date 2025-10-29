# SistemaDifusoRecomendacionNutricional
Este proyecto implementa un sistema de inferencia difuso que genera recomendaciones nutricionales personalizadas en función de variables como edad, peso, altura y sexo.
El modelo está construido con Python, Flask y scikit-fuzzy, y expone un endpoint REST para interactuar con el sistema.
---
## 📁 Estructura del proyecto

```bash
SistemaDifusoRecomendacionNutricional/
│
├── backend/
│   ├── app/
│   │   ├── __init__.py          # Inicializa la app Flask
│   │   ├── fuzzy_model.py       # Lógica difusa (reglas y variables)
│   │   ├── routes.py            # Rutas del API (endpoints)
│   │   └── utils.py             # Funciones auxiliares
│   │
│   ├── tests/
│   │   └── test_api.py          # Prueba del endpoint Flask
│   │
│   ├── run.py                   # Punto de entrada para iniciar el servidor
│   ├── requirements.txt         # Dependencias del backend
│   └── README.md                # Documentación del backend
│
└── frontend/                    # (Futuro) Interfaz de usuario
```
---

## 🧩 Requisitos Previos

Asegúrate de tener instaladas las siguientes herramientas:

- [Python 3.10+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/)
- [pip](https://pip.pypa.io/en/stable/)
- (Opcional) [Virtualenv](https://virtualenv.pypa.io/en/latest/)

---

## 🚀 Instalación y Ejecución del Backend

### 1️⃣ Clonar el repositorio

```bash
git clone https://github.com/mf9857acut-cmd/SistemaDifusoRecomendacionNutricional.git
cd SistemaDifusoRecomendacionNutricional/backend
```
### 2️⃣ Crear y activar un entorno virtual

En Windows:
```bash
python -m venv env
env\Scripts\activate
```
### 3️⃣ Instalar dependencias
```bash
pip install -r requirements.txt
```

#### 📦 Para generar el archivo requirements.txt de forma automática:
```bash
pip freeze > requirements.txt
```
### 4️⃣ Ejecutar el servidor Flask
```bash
python run.py
```
El servidor quedará disponible en:
👉 http://127.0.0.1:5000

## 🧪 Probar el Endpoint

Se puede probar el servicio con curl o Postman.

🧭 Ejemplo con curl:
```bash
curl -X POST http://127.0.0.1:5000/api/recomendacion \
     -H "Content-Type: application/json" \
     -d '{"edad":28,"peso":75,"altura":1.75,"sexo":"M"}'
```

📤 Respuesta esperada:
```bash
{
  "edad": 28,
  "peso": 75,
  "altura": 1.75,
  "sexo": "M",
  "imc": 24.49,
  "valor_difuso": 5.67,
  "recomendacion": "Balanceada"
}
```
## 🧰 Pruebas automáticas

Se puede modificar el script en backend/tests/test_api.py para probar automáticamente el endpoint:
``` python
import requests

url = "http://127.0.0.1:5000/api/recomendacion"
payload = {"edad": 28, "peso": 75, "altura": 1.75, "sexo": "M"}

response = requests.post(url, json=payload)
print(response.status_code)
print(response.json())
```

Ejecuta la prueba:
```bash
python backend/tests/test_api.py
```

## 🧠 Tecnologías utilizadas

- Python 3
- Flask — Servidor web ligero
- scikit-fuzzy — Motor de inferencia difusa
- NumPy — Cálculos numéricos
- Requests — Pruebas HTTP del endpoint