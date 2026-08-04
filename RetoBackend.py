from flask import Flask, request, jsonify

app = Flask(__name__)

# Ruta raíz de cortesía para verificar que el servidor está encendido
@app.route('/')
def inicio():
    return jsonify({
        "estado": "Servidor corriendo correctamente",
        "mensaje": "Usa Postman para enviar peticiones POST a /ejercicio1, /ejercicio2, etc."
    })

# Función auxiliar para verificar si un número es primo
def es_primo(n):
    if n <= 1:
        return False
    for i in range(2, int(abs(n)**0.5) + 1):
        if n % i == 0:
            return False
    return True

# 1. Suma de dígitos de un número de 2 dígitos
@app.route('/ejercicio1', methods=['POST'])
def ejercicio1():
    datos = request.get_json()
    num = datos.get('numero')
    
    if num is None or not (-99 <= num <= 99 and (abs(num) >= 10)):
        return jsonify({"error": "Debe ser un número entero de dos dígitos"}), 400
    
    num_abs = abs(num)
    d1 = num_abs // 10
    d2 = num_abs % 10
    suma = d1 + d2
    
    return jsonify({
        "numero": num,
        "suma_digitos": suma
    })

# 2. Número de 2 dígitos: primo y negativo
@app.route('/ejercicio2', methods=['POST'])
def ejercicio2():
    datos = request.get_json()
    num = datos.get('numero')
    
    if num is None or not (-99 <= num <= 99 and (abs(num) >= 10)):
        return jsonify({"error": "Debe ser un número entero de dos dígitos"}), 400
    
    primo = es_primo(abs(num))
    negativo = num < 0
    
    return jsonify({
        "numero": num,
        "es_primo": primo,
        "es_negativo": negativo,
        "cumple_ambos": primo and negativo
    })

# 3. Número de 2 dígitos: si sus dos dígitos son primos
@app.route('/ejercicio3', methods=['POST'])
def ejercicio3():
    datos = request.get_json()
    num = datos.get('numero')
    
    if num is None or not (-99 <= num <= 99 and (abs(num) >= 10)):
        return jsonify({"error": "Debe ser un número entero de dos dígitos"}), 400
    
    num_abs = abs(num)
    d1 = num_abs // 10
    d2 = num_abs % 10
    
    d1_primo = es_primo(d1)
    d2_primo = es_primo(d2)
    
    return jsonify({
        "numero": num,
        "digito1": d1,
        "digito1_es_primo": d1_primo,
        "digito2": d2,
        "digito2_es_primo": d2_primo,
        "ambos_digitos_primos": d1_primo and d2_primo
    })

# 4. Dos números de 2 dígitos: suma origina un número par
@app.route('/ejercicio4', methods=['POST'])
def ejercicio4():
    datos = request.get_json()
    num1 = datos.get('num1')
    num2 = datos.get('num2')
    
    if num1 is None or num2 is None:
        return jsonify({"error": "Debe enviar num1 y num2"}), 400
        
    suma = num1 + num2
    es_par = (suma % 2 == 0)
    
    return jsonify({
        "num1": num1,
        "num2": num2,
        "suma": suma,
        "suma_es_par": es_par
    })

# 5. Número de 3 dígitos: posición del mayor dígito
@app.route('/ejercicio5', methods=['POST'])
def ejercicio5():
    datos = request.get_json()
    num = datos.get('numero')
    
    if num is None or not (100 <= abs(num) <= 999):
        return jsonify({"error": "Debe ser un número de tres dígitos"}), 400
    
    num_abs = abs(num)
    d1 = num_abs // 100
    d2 = (num_abs // 10) % 10
    d3 = num_abs % 10
    
    mayor = max(d1, d2, d3)
    posiciones = []
    if d1 == mayor: posiciones.append("Centenas (Posición 1)")
    if d2 == mayor: posiciones.append("Decenas (Posición 2)")
    if d3 == mayor: posiciones.append("Unidades (Posición 3)")
    
    return jsonify({
        "numero": num,
        "digito_mayor": mayor,
        "posicion": posiciones
    })

# 6. Número de 3 dígitos: algún dígito es múltiplo de los otros
@app.route('/ejercicio6', methods=['POST'])
def ejercicio6():
    datos = request.get_json()
    num = datos.get('numero')
    
    if num is None or not (100 <= abs(num) <= 999):
        return jsonify({"error": "Debe ser un número de tres dígitos"}), 400
    
    num_abs = abs(num)
    digitos = [num_abs // 100, (num_abs // 10) % 10, num_abs % 10]
    
    es_multiplo = False
    detalles = []
    
    for i in range(3):
        for j in range(3):
            if i != j and digitos[j] != 0:
                if digitos[i] % digitos[j] == 0:
                    es_multiplo = True
                    detalles.append(f"{digitos[i]} es múltiplo de {digitos[j]}")
                    
    return jsonify({
        "numero": num,
        "algun_multiplo": es_multiplo,
        "coincidencias": detalles
    })

# 7. Tres enteros: cuál es el mayor usando solo 2 variables
@app.route('/ejercicio7', methods=['POST'])
def ejercicio7():
    datos = request.get_json()
    a = datos.get('num1') # Primera variable
    b = datos.get('num2') # Segunda variable
    
    if a is None or b is None or datos.get('num3') is None:
        return jsonify({"error": "Debe enviar num1, num2 y num3"}), 400

    if b > a:
        a = b
        
    b = datos.get('num3') # Reutilizamos la segunda variable 'b' para el tercer número
    if b > a:
        a = b
        
    return jsonify({
        "numero_mayor": a
    })

# 8. Número de 5 dígitos: determinar si es Capicúa
@app.route('/ejercicio8', methods=['POST'])
def ejercicio8():
    datos = request.get_json()
    num = datos.get('numero')
    
    if num is None or not (10000 <= abs(num) <= 99999):
        return jsonify({"error": "Debe ser un número de cinco dígitos"}), 400
    
    s = str(abs(num))
    es_capicua = (s == s[::-1])
    
    return jsonify({
        "numero": num,
        "es_capicua": es_capicua
    })

# 9. Número de 4 dígitos: segundo dígito igual al penúltimo
@app.route('/ejercicio9', methods=['POST'])
def ejercicio9():
    datos = request.get_json()
    num = datos.get('numero')
    
    if num is None or not (1000 <= abs(num) <= 9999):
        return jsonify({"error": "Debe ser un número de cuatro dígitos"}), 400
    
    num_abs = abs(num)
    segundo = (num_abs // 100) % 10
    penultimo = (num_abs // 10) % 10
    
    return jsonify({
        "numero": num,
        "segundo_digito": segundo,
        "penultimo_digito": penultimo,
        "son_iguales": segundo == penultimo
    })

# 10. Diferencia <= 10: mostrar enteros comprendidos
@app.route('/ejercicio10', methods=['POST'])
def ejercicio10():
    datos = request.get_json()
    n1 = datos.get('num1')
    n2 = datos.get('num2')
    
    if n1 is None or n2 is None:
        return jsonify({"error": "Debe enviar num1 y num2"}), 400
        
    menor = min(n1, n2)
    mayor = max(n1, n2)
    diferencia = mayor - menor
    
    if diferencia <= 10:
        comprendidos = list(range(menor + 1, mayor))
        return jsonify({
            "diferencia": diferencia,
            "cumple_condicion": True,
            "numeros_comprendidos": comprendidos
        })
    else:
        return jsonify({
            "diferencia": diferencia,
            "cumple_condicion": False,
            "mensaje": "La diferencia es mayor a 10"
        })

if __name__ == '__main__':
    app.run(debug=True)
