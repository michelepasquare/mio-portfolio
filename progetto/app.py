from flask import Flask, render_template

app = Flask(__name__)

voci_menu = [
    {"nome": "Pagina principale", "endpoint": "home"},
    {"nome": "Menù ristorante", "endpoint": "ristorante"},
    {"nome": "Menù bar", "endpoint": "bar"}
]

@app.route("/")
def home():
    return render_template("Progetto_Index.html", voci_menu=voci_menu)

@app.route("/Ristorante")
def ristorante():
    return render_template("Progetto_Ristorante.html", voci_menu=voci_menu)

@app.route("/Bar")
def bar():
    return render_template("Progetto_Bar.html", voci_menu=voci_menu)

if __name__ == "__main__":
    app.run(debug=True)