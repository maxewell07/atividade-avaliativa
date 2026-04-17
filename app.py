from flask import Flask, jsonify

app = Flask(__name__)

usuarios = [
    {"id": 1, "nome": "Maria"},
    {"id": 2, "nome": "Yan"},
    {"id": 3, "nome": "Maxwell"}
]


@app.route("/", methods=["GET"])
def home():
    return jsonify({"mensagem": "API de usuários - Acesse /usuarios"})


@app.route("/usuarios", methods=["GET"])
def listar_usuarios():
    return jsonify(usuarios)

if __name__ == "__main__":
    app.run(port=5001)