from flask import Flask, render_template, request

app = Flask(__name__)

voci_menu = [
    {"nome": "Pagina principale", "url": "/"},
    {"nome": "Menù ristorante", "url": "/Ristorante"},
    {"nome": "Menù bar", "url": "/Bar"}
]

@app.route("/", methods=["GET", "POST"])
def home():
    messaggio = ""
    if request.method == "POST":
        nome = request.form["nome"]
        persone = request.form["persone"]
        messaggio = "Grazie " + nome + ", tavolo prenotato per " + persone + " persone!"
    
    return render_template("Progetto_Index.html", voci_menu=voci_menu, messaggio=messaggio)

@app.route("/Ristorante")
def ristorante():
    return render_template("Progetto_Ristorante.html", voci_menu=voci_menu)

@app.route("/Bar")
def bar():
    return render_template("Progetto_Bar.html", voci_menu=voci_menu)

if __name__ == "__main__":
    app.run(debug=True)