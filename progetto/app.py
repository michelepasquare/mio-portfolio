from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("Progetto_Index.html")

@app.route("/Ristorante")
def ristorante():
    return render_template("Progetto_Ristorante")

@app.route("/Bar")
def bar():
    return render_template("Progetto_Bar")

if __name__ == "__main__":
    app.run(debug= True)

    