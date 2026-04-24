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
    
    
# EJERCICIO 2 - API que devuelva la CUIT de un beneficiario dado un DNI  
@app.get('/api/cuit')
def get_cuit() :
    dni = request.args.get('dni')
    genero = request.args.get('genero', '').upper() 

    if not is_valid_dni(dni):
        return jsonify({"error": "DNI invalido. Debe contener solo numeros."}), 400
    
    prefix = get_prefix(genero)
    
    z = calcular_modulo_11(prefix, dni)
    
    if z == 10:
        prefix = 23
        z = calcular_modulo_11(prefix, dni)
    
    cuit = f"{prefix}-{dni}-{z}" 
    return jsonify({"cuit": cuit}),200

  
def get_prefix(genero: str) -> int:
    return 20 if genero == 'M' else 27
   
def is_valid_dni(dni: str | None) -> bool:
    return bool(dni) and dni.isdigit()

def calcular_modulo_11(prefijo: int, dni: str) -> int:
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