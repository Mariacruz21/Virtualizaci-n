import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key')

# Base de datos en memoria
estudiantes = []
contador_id = 1


# ==============================
# Ruta principal
# ==============================
@app.route('/')
def inicio():
    return jsonify({
        "mensaje": "API de Estudiantes funcionando correctamente"
    })


# ==============================
# Obtener todos los estudiantes
# ==============================
@app.route('/estudiantes', methods=['GET'])
def obtener_estudiantes():
    return jsonify(estudiantes), 200


# ==============================
# Obtener estudiante por ID
# ==============================
@app.route('/estudiantes/<int:id>', methods=['GET'])
def obtener_estudiante(id):
    for estudiante in estudiantes:
        if estudiante["id"] == id:
            return jsonify(estudiante), 200

    return jsonify({
        "error": "Estudiante no encontrado"
    }), 404


# ==============================
# Crear estudiante
# ==============================
@app.route('/estudiantes', methods=['POST'])
def crear_estudiante():
    global contador_id

    data = request.get_json()

    # Validación básica
    if not data:
        return jsonify({"error": "Debe enviar datos en formato JSON"}), 400

    if "nombre" not in data or "edad" not in data or "carrera" not in data:
        return jsonify({
            "error": "Faltan campos obligatorios (nombre, edad, carrera)"
        }), 400

    nuevo_estudiante = {
        "id": contador_id,
        "nombre": data["nombre"],
        "edad": data["edad"],
        "carrera": data["carrera"]
    }

    estudiantes.append(nuevo_estudiante)
    contador_id += 1

    return jsonify(nuevo_estudiante), 201


# ==============================
# Actualizar estudiante
# ==============================
@app.route('/estudiantes/<int:id>', methods=['PUT'])
def actualizar_estudiante(id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "Debe enviar datos en formato JSON"}), 400

    for estudiante in estudiantes:
        if estudiante["id"] == id:
            estudiante["nombre"] = data.get("nombre", estudiante["nombre"])
            estudiante["edad"] = data.get("edad", estudiante["edad"])
            estudiante["carrera"] = data.get("carrera", estudiante["carrera"])

            return jsonify(estudiante), 200

    return jsonify({"error": "Estudiante no encontrado"}), 404


# ==============================
# Eliminar estudiante
# ==============================
@app.route('/estudiantes/<int:id>', methods=['DELETE'])
def eliminar_estudiante(id):
    for estudiante in estudiantes:
        if estudiante["id"] == id:
            estudiantes.remove(estudiante)
            return jsonify({
                "mensaje": "Estudiante eliminado correctamente"
            }), 200

    return jsonify({"error": "Estudiante no encontrado"}), 404


# ==============================
# Ejecutar aplicación
# ==============================
if __name__ == '__main__':
    app.run(
        debug=os.environ.get('FLASK_DEBUG', '1') == '1',
        host=os.environ.get('FLASK_RUN_HOST', '0.0.0.0'),
        port=int(os.environ.get('FLASK_RUN_PORT', 5000))
    )

