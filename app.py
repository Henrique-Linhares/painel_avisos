from flask import Flask, jsonify, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/avisos")
def avisos():
    return jsonify([
        {"id": 1, "titulo": "Prova de Computação em Nuvem", "descricao": "Dia 15/03"},
        {"id": 2, "titulo": "Avaliação de IoT", "descricao": "Dia 28/02"},
        {"id": 3, "titulo": "Avaliação de Aplicação Mobile", "descricao": "Dia 28/03"},
        {"id": 4, "titulo": "Avaliação de ChatBot", "descricao": "Dia 20/02"}
    ])

@app.route("/api/eventos")
def eventos():
    return jsonify({
        "status": "sucesso",
        "eventos": [
            {"nome": "Palestra Tech", "data": "10/04"},
            {"nome": "Workshop Python", "data": "12/04"}
        ]
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=True)