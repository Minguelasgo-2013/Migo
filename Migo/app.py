from flask import Flask, render_template, request, jsonify
from migo import Migo
import os

app = Flask(__name__, static_folder='static', static_url_path='/static')
migo = Migo()

@app.route('/')
def index():
    return render_template('index.html', nombre=migo.nombre)

@app.route('/api/hablar', methods=['POST'])
def hablar():
    data = request.json
    mensaje = data.get('mensaje', '')
    if not mensaje:
        return jsonify({'error': 'Mensaje vacío'}), 400

    respuesta = migo.responder(mensaje)
    return jsonify({
        'respuesta': respuesta,
        'estado': migo.obtener_estado()
    })

@app.route('/api/estado', methods=['GET'])
def estado():
    return jsonify(migo.obtener_estado())

@app.route('/api/privacidad', methods=['GET'])
def privacidad():
    return jsonify({
        'mensaje': '⚠️ Los chats pueden perderse si el servidor se reinicia. Estamos trabajando para solucionarlo.'
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)