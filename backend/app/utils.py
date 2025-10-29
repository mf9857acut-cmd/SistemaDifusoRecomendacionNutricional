from skfuzzy import control as ctrl

def calcular_imc(peso, altura):
    return peso / (altura ** 2)

def sexo_a_valor(sexo):
    return 1 if sexo.upper() == 'M' else 0

def interpretar_recomendacion(valor_difuso):
    if valor_difuso < 3:
        return "Baja en calorías"
    elif valor_difuso < 6:
        return "Balanceada"
    elif valor_difuso < 8:
        return "Alta en calorías"
    else:
        return "Alta en proteínas"

def simular_recomendacion(sistema_ctrl, edad, imc, sexo_valor):
    simulacion = ctrl.ControlSystemSimulation(sistema_ctrl)
    simulacion.input['edad'] = edad
    simulacion.input['imc'] = imc
    simulacion.input['sexo'] = sexo_valor
    simulacion.compute()
    return simulacion.output['recomendacion']
