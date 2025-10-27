# server.py
# IA online Solofix (servidor leve)
import re
from flask import Flask, request, jsonify
import pdfplumber
from io import BytesIO

app = Flask(__name__)

@app.route("/")
def home():
    return "IA Solofix Online ✅"

@app.route("/analyze", methods=["POST"])
def analyze():
    if "file" not in request.files:
        return jsonify({"error": "Nenhum PDF enviado."}), 400

    file = request.files["file"]
    pdf_bytes = file.read()

    texto_total = ""
    with pdfplumber.open(BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            texto_total += page.extract_text() or ""

    # Procurar nomes de estacas (ex: P15, P16F, etc)
    estacas = re.findall(r'\bP\d+[A-Z]?\b', texto_total)
    estacas_unicas = list(dict.fromkeys(estacas))

    # Simulação de "análise de erro"
    problemas = []
    for e in estacas_unicas:
        # Simula IA: se a estaca tem número ímpar → problema
        num = int(re.findall(r'\d+', e)[0])
        if num % 2 != 0:
            problemas.append(f"{e}: leitura anômala detectada (verificar curva)")

    if not problemas:
        problemas.append("Nenhum problema identificado ✅")

    return jsonify({"result": problemas})

if __name__ == "__main__":
    app.run()
