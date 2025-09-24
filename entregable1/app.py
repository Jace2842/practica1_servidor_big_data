from flask import Flask, redirect, request, session, jsonify, make_response, url_for
from datetime import timedelta

app = Flask(__name__)
app.secret_key = "CHANGE_ME_IN_PRODUCTION"
app.permanent_session_lifetime = timedelta(minutes=20)
app.config["SESSION_COOKIE_SECURE"] = True  # Solo por HTTPS en producción
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

def cookie_flags(resp):
    # Forzar flags en cookies de sesión si el servidor está detrás de HTTPS
    # En desarrollo, podéis parametrizar por entorno o encabezado X-Forwarded-Proto.
    # En Flask moderno, lo recomendable es usar app.config para esto.
    return resp

@app.route("/login", methods=["POST"])
def login():
    user = request.form.get("user")
    if not user:
        return jsonify({"error": "user required"}), 400
    session.permanent = True
    session["user"] = user
    resp = make_response(jsonify({"ok": True, "user": user}))
    return cookie_flags(resp)

@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"ok": True})
@app.route('/inseguro')
def inseguro_index():
    return "Página insegura"

@app.route('/inseguro_login/<username>')
def inseguro_login(username):
    # Asigna role "user" por defecto
    resp = make_response(f"Sesión insegura iniciada para {username}.")
    # Cookies sin firmar (vulnerable)
    resp.set_cookie('username', username)
    resp.set_cookie('role', 'user')
    return resp

@app.route("/seguro")
def seguro():
    # Requiere sesión y pretende servirse solo por HTTPS
    if "user" not in session:
        return jsonify({"error": "unauthorized"}), 401
    # (Opcional) Comprobar esquema si el proxy pasa X-Forwarded-Proto
    scheme = request.headers.get("X-Forwarded-Proto", request.scheme)
    if scheme != "https":
        return jsonify({"error": "use https"}), 400
    return jsonify({"secret": "contenido solo para usuarios autenticados por HTTPS"})

if __name__ == "__main__":
    app.run(debug=True)