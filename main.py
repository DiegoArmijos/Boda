from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)
DATOS_FILE = "confirmaciones.json"

def leer_confirmaciones():
    try:
        with open(DATOS_FILE, "r") as f:
            data = json.load(f)
            return data.get("lista", [])
    except Exception:
        return []

def guardar_confirmacion(datos):
    confirmaciones = leer_confirmaciones()
    confirmaciones.append(datos)

    total_ceremonia          = sum(1 for c in confirmaciones if c.get("asistencia") == "ceremonia")
    total_ceremonia_almuerzo = sum(1 for c in confirmaciones if c.get("asistencia") == "ceremonia_almuerzo")
    total_no                 = sum(1 for c in confirmaciones if c.get("asistencia") == "no")

    # Sumar personas reales
    personas_ceremonia = sum(
        int(c.get("personas_count", 1))
        for c in confirmaciones if c.get("asistencia") == "ceremonia"
    )
    personas_ceremonia_almuerzo = sum(
        int(c.get("personas_count", 1))
        for c in confirmaciones if c.get("asistencia") == "ceremonia_almuerzo"
    )

    resultado = {
        "resumen": {
            "total_respuestas": len(confirmaciones),
            "solo_ceremonia": {
                "confirmaciones": total_ceremonia,
                "personas": personas_ceremonia
            },
            "ceremonia_y_almuerzo": {
                "confirmaciones": total_ceremonia_almuerzo,
                "personas": personas_ceremonia_almuerzo
            },
            "no_asisten": total_no
        },
        "lista": confirmaciones
    }

    with open(DATOS_FILE, "w") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=2)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/confirmar", methods=["POST"])
def confirmar():
    datos = request.get_json()
    if not datos or not datos.get("nombre"):
        return jsonify({"error": "Faltan datos"}), 400
    if datos.get("asistencia") not in ("ceremonia", "ceremonia_almuerzo", "no"):
        return jsonify({"error": "Opción de asistencia inválida"}), 400
    guardar_confirmacion(datos)
    return jsonify({"ok": True}), 200

@app.route("/admin")
def admin():
    confirmaciones = leer_confirmaciones()
    total_ceremonia          = sum(1 for c in confirmaciones if c.get("asistencia") == "ceremonia")
    total_ceremonia_almuerzo = sum(1 for c in confirmaciones if c.get("asistencia") == "ceremonia_almuerzo")
    total_no                 = sum(1 for c in confirmaciones if c.get("asistencia") == "no")

    personas_ceremonia = sum(
        int(c.get("personas_count", 1))
        for c in confirmaciones if c.get("asistencia") == "ceremonia"
    )
    personas_ceremonia_almuerzo = sum(
        int(c.get("personas_count", 1))
        for c in confirmaciones if c.get("asistencia") == "ceremonia_almuerzo"
    )

    return jsonify({
        "total_respuestas": len(confirmaciones),
        "solo_ceremonia": {
            "confirmaciones": total_ceremonia,
            "personas": personas_ceremonia
        },
        "ceremonia_y_almuerzo": {
            "confirmaciones": total_ceremonia_almuerzo,
            "personas": personas_ceremonia_almuerzo
        },
        "no_asisten": total_no,
        "lista": confirmaciones
    })

if __name__ == "__main__":
    app.run(debug=True)