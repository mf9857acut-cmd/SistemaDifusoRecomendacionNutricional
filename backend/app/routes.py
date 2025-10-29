from flask import Blueprint, request, jsonify
from app.fuzzy_model import sistema_ctrl
from app.utils import calcular_imc, sexo_a_valor, interpretar_recomendacion, simular_recomendacion

routes = Blueprint('routes', __name__)

@routes.route('/api/recomendacion', methods=['POST'])
def obtener_recomendacion():
    try:
        datos = request.get_json()
        edad_input = float(datos['edad'])
        peso_input = float(datos['peso'])
        altura_input = float(datos['altura'])
        sexo_input = datos['sexo']

        imc_input = calcular_imc(peso_input, altura_input)
        sexo_valor = sexo_a_valor(sexo_input)

        valor_difuso = simular_recomendacion(sistema_ctrl, edad_input, imc_input, sexo_valor)
        texto = interpretar_recomendacion(valor_difuso)

        return jsonify({
            "edad": edad_input,
            "peso": peso_input,
            "altura": altura_input,
            "sexo": sexo_input,
            "imc": round(imc_input, 2),
            "valor_difuso": round(valor_difuso, 2),
            "recomendacion": texto
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400
