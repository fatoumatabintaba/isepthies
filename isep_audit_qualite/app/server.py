from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# Stockage temporaire
UEA_LIST = []

@app.route("/")
def home():
    return """
    <h1>Bienvenue sur l'application</h1>
    <a href='/login'>Connexion</a> | <a href='/contact'>Contact</a>
    """

@app.route("/contact")
def contact():
    return "<h1>Page Contact</h1>"

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        if email == "admin@isep.sn" and password == "admin123":
            return redirect(url_for("dashboard"))
        else:
            return """
            <h1>Connexion</h1>
            <p id='error-message'>Identifiants invalides</p>
            <a href='/login'>Retour</a>
            """
    return """
    <h1>Connexion</h1>
    <form method='POST'>
        <input type='text' name='email' placeholder='Email'>
        <input type='password' name='password' placeholder='Mot de passe'>
        <button id='submit' type='submit'>Se connecter</button>
    </form>
    """

@app.route("/dashboard")
def dashboard():
    return """
    <h1>Tableau de bord</h1>
    <a href='/ajouter_uea'>Ajouter UEA</a>
    <ul>
    """ + "".join([f"<li>{uea}</li>" for uea in UEA_LIST]) + "</ul>"

@app.route("/ajouter_uea", methods=["GET", "POST"])
def ajouter_uea():
    if request.method == "POST":
        nom = request.form.get("nom")
        code = request.form.get("code")
        if nom and code:
            UEA_LIST.append(f"{nom} ({code})")
            return redirect(url_for("dashboard"))
        else:
            return "<p id='error-message'>Champs manquants</p><a href='/ajouter_uea'>Retour</a>"
    return """
    <h1>Ajouter UEA</h1>
    <form method='POST'>
        <input type='text' name='nom' placeholder='Nom'>
        <input type='text' name='code' placeholder='Code'>
        <button id='submit' type='submit'>Valider</button>
    </form>
    """

if __name__ == "__main__":
    app.run(debug=True)
