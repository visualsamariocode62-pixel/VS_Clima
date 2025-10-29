from flask import Flask, render_template, request
import io, sys, runpy, builtins
import pandas as pd

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    # Leer los departamentos desde el CSV
    archivo = "datos_meteorologicos_colombia.csv"
    dg = pd.read_csv(archivo)
    departamentos_unicos = dg["departamento"].unique()
    departamentos = {i+1: depto for i, depto in enumerate(departamentos_unicos)}

    salida = ""

    if request.method == "POST":
        opcion_usuario = request.form.get("opcion")

        buffer = io.StringIO()
        sys.stdout = buffer

        input_original = builtins.input
        builtins.input = lambda prompt=None: opcion_usuario

        try:
            runpy.run_path("clima.py", run_name="__main__")
        except Exception as e:
            print("❌ Error durante la ejecución:", e)

        sys.stdout = sys.__stdout__
        builtins.input = input_original

        salida = buffer.getvalue()
        buffer.close()

    return render_template("index.html", departamentos=departamentos, salida=salida)

if __name__ == "__main__":
    app.run(debug=True)