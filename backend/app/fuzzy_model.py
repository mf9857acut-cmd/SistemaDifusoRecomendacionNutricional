import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# === Definición de entradas y salida ===
edad = ctrl.Antecedent(np.arange(0, 101, 1), 'edad')
imc = ctrl.Antecedent(np.arange(10, 41, 1), 'imc')
sexo = ctrl.Antecedent(np.arange(0, 1.1, 0.1), 'sexo')  # 0=femenino, 1=masculino
recomendacion = ctrl.Consequent(np.arange(0, 11, 1), 'recomendacion')

# === Funciones de membresía ===
edad['joven'] = fuzz.trimf(edad.universe, [0, 20, 35])
edad['adulto'] = fuzz.trimf(edad.universe, [30, 50, 65])
edad['mayor'] = fuzz.trimf(edad.universe, [60, 80, 100])

imc['bajo'] = fuzz.trimf(imc.universe, [10, 17, 20])
imc['normal'] = fuzz.trimf(imc.universe, [18, 23, 26])
imc['sobrepeso'] = fuzz.trimf(imc.universe, [25, 28, 32])
imc['obesidad'] = fuzz.trimf(imc.universe, [30, 35, 40])

sexo['femenino'] = fuzz.trimf(sexo.universe, [0, 0, 0.4])
sexo['masculino'] = fuzz.trimf(sexo.universe, [0.6, 1, 1])

recomendacion['baja_cal'] = fuzz.trimf(recomendacion.universe, [0, 0, 4])
recomendacion['balanceada'] = fuzz.trimf(recomendacion.universe, [3, 5, 7])
recomendacion['alta_cal'] = fuzz.trimf(recomendacion.universe, [6, 10, 10])
recomendacion['alta_prot'] = fuzz.trimf(recomendacion.universe, [8, 10, 10])

# === Reglas ===
reglas = [
    ctrl.Rule(sexo['femenino'] & imc['bajo'], recomendacion['alta_cal']),
    ctrl.Rule(sexo['femenino'] & imc['normal'], recomendacion['balanceada']),
    ctrl.Rule(sexo['femenino'] & imc['sobrepeso'], recomendacion['baja_cal']),
    ctrl.Rule(sexo['masculino'] & imc['bajo'], recomendacion['alta_prot']),
    ctrl.Rule(sexo['masculino'] & imc['normal'], recomendacion['balanceada']),
    ctrl.Rule(sexo['masculino'] & imc['obesidad'], recomendacion['baja_cal']),
    ctrl.Rule(edad['mayor'] & imc['bajo'], recomendacion['alta_prot'])
]

# Sistema de control
sistema_ctrl = ctrl.ControlSystem(reglas)
