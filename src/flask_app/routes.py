from flask import Flask, render_template, request, redirect, url_for, abort
from src.database.db import select, select_one, execute
from src.analyze.gameplay_log import analyze_gameplay_logs


flask_app = Flask(
    __name__,
    template_folder="../../templates",
    static_folder="../../static"
    )

@flask_app.route("/")
def home():
    return redirect(url_for("score_history"))


@flask_app.route("/scores")
def score_history():
    players = select("SELECT id, name FROM players ORDER BY name")
    player_id = request.args.get("player", type=int)
    scores = select(
        "SELECT score, played_at FROM game_scores WHERE player_id = ? ORDER BY rowid",
        (player_id,),
    ) if player_id is not None else []
    values = [row["score"] for row in scores]
    low, high = min(values + [0]), max(values + [1])
    points = [
        (60 + 560 * index / max(1, len(values) - 1), 195 - 165 * (value - low) / (high - low))
        for index, value in enumerate(values)
    ]
    return render_template(
        "scores.html", players=players, player_id=player_id, scores=scores,
        points=points, low=low, high=high,
    )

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

@flask_app.route("/edit_log/<table>/<int:log_id>", methods=["GET", "POST"])
def edit_log(table, log_id):
    if request.method == "POST":
        if table == "gameplay_logs":
            created_at = request.form.get("created_at")
            anonymous_id = request.form.get("anonymous_id")
            game_level = request.form.get("game_level")
            concept_difficulty = request.form.get("concept_difficulty")
            score_delta = request.form.get("score_delta")
            execute(
                "UPDATE gameplay_logs SET created_at = ?, anonymous_id = ?, game_level = ?, concept_difficulty = ?, score_delta = ? WHERE id = ?",
                (created_at, anonymous_id, game_level, concept_difficulty, score_delta, log_id)
            )
        return redirect(url_for("showdata"))
    else:
        if table == "gameplay_logs":
            row = select_one("SELECT * FROM gameplay_logs WHERE id = ?", (log_id,))
        if not row:
            return abort(404, description="Log not found.")
        return render_template("edit_log.html", table=table, log_id=log_id, current_row=row)


@flask_app.route("/delete_log/<table>/<int:log_id>", methods=["GET"])
def delete_log(table, log_id):
    if table == "gameplay_logs":
        execute("DELETE FROM gameplay_logs WHERE id = ?", (log_id,))
    return redirect(url_for("showdata"))


@flask_app.route("/analyze_gameplay_logs")
def analyze_gameplay_logs_route():
    analyze_result = analyze_gameplay_logs()
    return render_template("analyze_gameplay_logs.html", analyze_result=analyze_result)
