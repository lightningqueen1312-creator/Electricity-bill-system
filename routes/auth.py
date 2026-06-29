from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from config import Config

auth_bp = Blueprint("auth", __name__)


# -----------------------------
# Admin Login
# -----------------------------
@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if (
            username == Config.ADMIN_USERNAME and
            password == Config.ADMIN_PASSWORD
        ):

            session["admin"] = True

            flash(
                "Login Successful!",
                "success"
            )

            return redirect(
                url_for("admin.admin_panel")
            )

        flash(
            "Invalid Username or Password",
            "danger"
        )

    return render_template("login.html")


# -----------------------------
# Logout
# -----------------------------
@auth_bp.route("/logout")
def logout():

    session.pop("admin", None)

    flash(
        "Logged out successfully.",
        "success"
    )

    return redirect(
        url_for("auth.login")
    )