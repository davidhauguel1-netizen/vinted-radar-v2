from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<h1>VINTED RADAR</h1>
<p>Ton tableau de bord est prêt.</p>

<form>
  <input placeholder="Ex : Ralph Lauren">
  <input type="number" placeholder="Prix maximum (€)">
  <button type="button">Ajouter une recherche</button>
</form>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
