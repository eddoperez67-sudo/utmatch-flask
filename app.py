import os
from datetime import date

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, session, url_for
from pymysql.err import MySQLError
from werkzeug.security import check_password_hash, generate_password_hash

from db import get_connection

load_dotenv()


def create_app():
    app = Flask(__name__)
    app.secret_key = os.getenv("SECRET_KEY", "cambia-esta-clave-en-produccion")

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/explorar")
    def explorar():
        if "user_id" not in session:
            flash("Inicia sesión para explorar perfiles.", "info")
            return redirect(url_for("login"))

        perfiles = [
            {"nombre": "Andrea", "carrera": "Tecnologías de la Información", "intereses": "Cine, programación, café"},
            {"nombre": "Carlos", "carrera": "Mecatrónica", "intereses": "Robótica, música, senderismo"},
            {"nombre": "Sofía", "carrera": "Diseño Digital", "intereses": "Ilustración, videojuegos, lectura"},
        ]
        return render_template("explorar.html", perfiles=perfiles)

    @app.route("/sobre-nosotros")
    def sobre_nosotros():
        return render_template("sobre_nosotros.html")

    @app.route("/ayuda")
    def ayuda():
        return render_template("ayuda.html")

    @app.route("/registro", methods=["GET", "POST"])
    def registro():
        if request.method == "POST":
            nombre = request.form.get("nombre", "").strip()
            email = request.form.get("email", "").strip().lower()
            fecha_nacimiento = request.form.get("fecha_nacimiento", "")
            genero = request.form.get("genero", "")
            password = request.form.get("password", "")
            confirmar = request.form.get("confirmar", "")

            if not all([nombre, email, fecha_nacimiento, genero, password, confirmar]):
                flash("Completa todos los campos.", "error")
                return redirect(url_for("registro"))

            if password != confirmar:
                flash("Las contraseñas no coinciden.", "error")
                return redirect(url_for("registro"))

            if not email.endswith(".edu.mx") and "ut" not in email:
                flash("Usa tu correo institucional.", "error")
                return redirect(url_for("registro"))

            password_hash = generate_password_hash(password)

            try:
                with get_connection() as connection:
                    with connection.cursor() as cursor:
                        cursor.execute(
                            """
                            INSERT INTO usuarios
                                (nombre, email, fecha_nacimiento, genero, password_hash)
                            VALUES (%s, %s, %s, %s, %s)
                            """,
                            (nombre, email, fecha_nacimiento, genero, password_hash),
                        )
                    connection.commit()
            except MySQLError as exc:
                if exc.args and exc.args[0] == 1062:
                    flash("Ese correo ya está registrado.", "error")
                else:
                    flash("No se pudo crear la cuenta. Revisa la conexión con XAMPP.", "error")
                return redirect(url_for("registro"))

            flash("Cuenta creada. Ya puedes iniciar sesión.", "success")
            return redirect(url_for("login"))

        return render_template("registro.html", max_birthdate=date.today().isoformat())

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")

            try:
                with get_connection() as connection:
                    with connection.cursor() as cursor:
                        cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
                        user = cursor.fetchone()
            except MySQLError:
                flash("No se pudo conectar con la base de datos.", "error")
                return redirect(url_for("login"))

            if not user or not check_password_hash(user["password_hash"], password):
                flash("Correo o contraseña incorrectos.", "error")
                return redirect(url_for("login"))

            session["user_id"] = user["id"]
            session["user_name"] = user["nombre"]
            flash(f"Bienvenido, {user['nombre']}.", "success")
            return redirect(url_for("explorar"))

        return render_template("login.html")

    @app.route("/logout")
    def logout():
        session.clear()
        flash("Sesión cerrada correctamente.", "success")
        return redirect(url_for("index"))

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
