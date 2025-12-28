from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import os

app = Flask(__name__)

# Carpeta principal de subida
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Crear subcarpetas si no existen
for sub in ["pdf", "imagenes", "ejercicios", "otros"]:
    os.makedirs(os.path.join(UPLOAD_FOLDER, sub), exist_ok=True)

# Función para decidir carpeta según extensión
def obtener_subcarpeta(filename):
    if filename.endswith(".pdf"):
        return "pdf"
    elif filename.endswith(".png") or filename.endswith(".jpg") or filename.endswith(".jpeg"):
        return "imagenes"
    elif filename.endswith(".zip") or filename.endswith(".rar"):
        return "ejercicios"
    else:
        return "otros"

@app.route("/")
def index():
    archivos = []
    for sub in ["pdf", "imagenes", "ejercicios", "otros"]:
        carpeta = os.path.join(app.config["UPLOAD_FOLDER"], sub)
        for nombre in os.listdir(carpeta):
            archivos.append((nombre, sub))
    return render_template("index.html", archivos=archivos)

@app.route("/upload", methods=["POST"])
def upload():
    archivo = request.files["archivo"]
    if archivo:
        subcarpeta = obtener_subcarpeta(archivo.filename)
        ruta = os.path.join(app.config["UPLOAD_FOLDER"], subcarpeta, archivo.filename)
        archivo.save(ruta)
    return redirect(url_for("index"))

@app.route("/uploads/<subcarpeta>/<filename>")
def descargar(subcarpeta, filename):
    return send_from_directory(os.path.join(app.config["UPLOAD_FOLDER"], subcarpeta), filename)

if __name__ == "__main__":
    app.run(debug=True)
