from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/maquina.html")   
def maquina():
    return render_template("maquina.html")

@app.route("/metodo.html")
def metodo():
    return render_template("metodo.html")

@app.route("/missoes.html")
def missoes():
    return render_template ()
if __name__ =="__main__":
    app.run(debug=True)
 