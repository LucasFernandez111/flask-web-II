from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)


# EJERCICIO 1 - API que devuelva la edad de una persona dada una fecha de nacimiento

@app.get('/api/age')
def age():
    birthdate_str = request.args.get('birthdate')

    if not birthdate_str:
        return jsonify({"error": "Falta el parámetro"}), 400
    try:
        birth_year = int(birthdate_str)
        current_year = datetime.now().year

        if birth_year > current_year:
            return jsonify({"error": "El año de nacimiento no puede ser mayor al actual"}), 400
        edad = current_year - birth_year
        return jsonify({"edad": edad})
    except ValueError:
        return jsonify({"error": "Formato de fecha invalido"}), 400
    
    dni_formateado = dni.zfill(8)

    cadena = f"{prefijo}{dni_formateado}"

    coeficientes = [5, 4, 3, 2, 7, 6, 5, 4, 3, 2]
    
    suma = 0
    for i in range(10):
        suma += int(cadena[i]) * coeficientes[i]
    
    resto = suma % 11
    
    resultado = 11 - resto
    
    if resultado == 11:
        return 0
    elif resultado == 10:
        return 10  
    else:
        return resultado