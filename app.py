from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/buscarcep", methods=["POST"])
def buscarcep():

    cep = request.form["cep"]

    endereco = requests.get("https://viacep.com.br/ws/" + cep + "/json/")

    dados = endereco.json()

    return render_template("index.html", dados=dados)


app.run(debug=True)
