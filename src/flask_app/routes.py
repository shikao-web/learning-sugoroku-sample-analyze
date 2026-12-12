from flask import Flask, render_template, request, redirect, url_for, abort
from src.database.db import select, execute

flask_app = Flask(
    __name__,
    template_folder="../../templates",
    static_folder="../../static"
    )

@flask_app.route("/")
def home():
    return redirect(url_for("dashboard"))

@flask_app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@flask_app.route("/showdata")
def showdata():
    max_showdata = request.args.get("max_showdata", default=10, type=int)
    try:
        max_showdata = int(max_showdata)
    except (TypeError, ValueError):
        max_showdata = 50
    if max_showdata <= 0:
        abort(400, description="max_showdata must be a positive integer.")
    elif max_showdata <= 50:
        gameplay_logs = select("SELECT * FROM gameplay_logs ORDER BY created_at DESC LIMIT ?", (max_showdata,))
    else:
        gameplay_logs = select("SELECT * FROM gameplay_logs ORDER BY created_at DESC LIMIT 50")
    return render_template("showdata.html", gameplay_logs=gameplay_logs)
