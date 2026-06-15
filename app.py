from flask import Flask, jsonify, abort
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # Permite la interoperabilidad con JavaScript más adelante

# Tasas de cambio simuladas para la práctica
TASA_EUR = 19.50
TASA_USD = 18.00
TASA_CAD = 13.20
TASA_GBP = 22.80

@app.route('/')
def inicio():
    return "API de Conversión de Divisas funcionando correctamente."

# Función auxiliar para procesar números enteros o decimales de forma segura
def transformar_cantidad(cantidad):
    try:
        return float(cantidad)
    except ValueError:
        abort(400, description="La cantidad ingresada debe ser un número válido.")

# 1. Euro a Pesos MX
@app.route('/api/eur-mxn/<cantidad>')
def eur_mxn(cantidad):
    num = transformar_cantidad(cantidad)
    return jsonify({"origen": "EUR", "destino": "MXN", "cantidad": num, "resultado": round(num * TASA_EUR, 2)})

# 2. Pesos MX a Euro
@app.route('/api/mxn-eur/<cantidad>')
def mxn_eur(cantidad):
    num = transformar_cantidad(cantidad)
    return jsonify({"origen": "MXN", "destino": "EUR", "cantidad": num, "resultado": round(num / TASA_EUR, 2)})

# 3. Dólar US a Pesos MX
@app.route('/api/usd-mxn/<cantidad>')
def usd_mxn(cantidad):
    num = transformar_cantidad(cantidad)
    return jsonify({"origen": "USD", "destino": "MXN", "cantidad": num, "resultado": round(num * TASA_USD, 2)})

# 4. Pesos MX a Dólar US
@app.route('/api/mxn-usd/<cantidad>')
def mxn_usd(cantidad):
    num = transformar_cantidad(cantidad)
    return jsonify({"origen": "MXN", "destino": "USD", "cantidad": num, "resultado": round(num / TASA_USD, 2)})

# 5. Dólar Canadiense a Pesos MX
@app.route('/api/cad-mxn/<cantidad>')
def cad_mxn(cantidad):
    num = transformar_cantidad(cantidad)
    return jsonify({"origen": "CAD", "destino": "MXN", "cantidad": num, "resultado": round(num * TASA_CAD, 2)})

# 6. Pesos MX a Dólar Canadiense
@app.route('/api/mxn-cad/<cantidad>')
def mxn_cad(cantidad):
    num = transformar_cantidad(cantidad)
    return jsonify({"origen": "MXN", "destino": "CAD", "cantidad": num, "resultado": round(num / TASA_CAD, 2)})

# 7. Libra a Pesos MX
@app.route('/api/gbp-mxn/<cantidad>')
def gbp_mxn(cantidad):
    num = transformar_cantidad(cantidad)
    return jsonify({"origen": "GBP", "destino": "MXN", "cantidad": num, "resultado": round(num * TASA_GBP, 2)})

# 8. Pesos MX a Libra
@app.route('/api/mxn-gbp/<cantidad>')
def gbp_mxp(cantidad):
    num = transformar_cantidad(cantidad)
    return jsonify({"origen": "MXN", "destino": "GBP", "cantidad": num, "resultado": round(num / TASA_GBP, 2)})

if __name__ == '__main__':
    app.run(debug=True)