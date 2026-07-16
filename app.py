import os

from flask import Flask, render_template, request

import plantilla as md
from config import Config


app = Flask(__name__)
app.config.from_object(Config)


@app.route("/", methods=["GET", "POST"])
def inicio():
    """
    Muestra la página principal.

    También permite recibir datos enviados mediante un formulario.
    """

    resultado = None

    if request.method == "POST":
        datos_formulario = request.form.to_dict()

        resultado = md.procesar_datos(datos_formulario)

    return render_template(
        "index.html",
        resultado=resultado
    )


@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def error_interno(error):
    return render_template("500.html"), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=app.config["DEBUG"]
    )