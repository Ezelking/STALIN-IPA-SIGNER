
from flask import Flask, request, jsonify
import zipfile
import plistlib
import io

app = Flask(__name__)

@app.after_request
def agregar_cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response

@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "app": "STALIN IPA STUDIO",
        "estado": "SERVIDOR ACTIVO",
        "version": "1.0"
    })

@app.route("/analizar", methods=["POST", "OPTIONS"])
def analizar():
    if request.method == "OPTIONS":
        return "", 204

    if "ipa" not in request.files:
        return jsonify({"error": "No se recibió ningún IPA"}), 400

    archivo = request.files["ipa"]

    try:
        contenido = io.BytesIO(archivo.read())

        with zipfile.ZipFile(contenido) as ipa:
            apps = [
                nombre for nombre in ipa.namelist()
                if nombre.startswith("Payload/")
                and nombre.endswith(".app/Info.plist")
            ]

            if not apps:
                return jsonify({
                    "error": "No se encontró Info.plist"
                }), 400

            with ipa.open(apps[0]) as plist:
                info = plistlib.load(plist)

        return jsonify({
            "estado": "ANÁLISIS COMPLETADO",
            "archivo": archivo.filename,
            "nombre": info.get(
                "CFBundleDisplayName",
                info.get("CFBundleName", "Desconocido")
            ),
            "version": info.get(
                "CFBundleShortVersionString", "Desconocida"
            ),
            "bundle_id": info.get(
                "CFBundleIdentifier", "Desconocido"
            )
        })

    except zipfile.BadZipFile:
        return jsonify({
            "error": "El archivo IPA no es un ZIP válido"
        }), 400

    except Exception as error:
        return jsonify({"error": str(error)}), 500

