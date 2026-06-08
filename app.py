from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/info")
def info():
    return render_template("info.html")

@app.route("/galeria")
def galeria():
    return render_template("galeria.html")

@app.route("/cuidados")
def cuidados():
    return render_template("cuidados.html")

@app.route("/juegos")
def juegos():
    return render_template("juegos.html")

@app.route("/contacto")
def contacto():
    return render_template("contacto.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
