from datetime import datetime

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from src.database.db import execute, select, select_one

api_app = FastAPI()

api_app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"https?://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class GameplayLog(BaseModel):
    created_at: datetime
    anonymous_id: str
    game_level: int
    concept_difficulty: float
    score_delta: float


@api_app.post("/post/gameplay_log", status_code=201)
def receive_gameplay_log(log: GameplayLog):
    sql = (
        "INSERT INTO gameplay_logs "
        "(created_at, anonymous_id, game_level, concept_difficulty, score_delta) "
        "VALUES (?, ?, ?, ?, ?)"
    )
    params = (
        log.created_at.isoformat(sep=" "),
        log.anonymous_id,
        log.game_level,
        log.concept_difficulty,
        log.score_delta,
    )
    execute(sql, params)

    return {"message": "Gameplay log received successfully."}


class PlayerInput(BaseModel):
    name: str = Field(min_length=1, max_length=40)


class ScoreInput(BaseModel):
    session_id: str = Field(min_length=1, max_length=64)
    score: int = Field(ge=-150, le=300)


@api_app.get("/players")
def players():
    return {"players": [dict(row) for row in select("SELECT id, name FROM players ORDER BY name")]}


@api_app.post("/players")
def register_player(player: PlayerInput):
    name = player.name.strip()
    if not name:
        raise HTTPException(422, "Player name is required")
    execute("INSERT INTO players (name) VALUES (?) ON CONFLICT(name) DO NOTHING", (name,))
    return dict(select_one("SELECT id, name FROM players WHERE name = ?", (name,)))


def require_player(player_id: int):
    if select_one("SELECT id FROM players WHERE id = ?", (player_id,)) is None:
        raise HTTPException(404, "Player not found")


@api_app.get("/players/{player_id}/scores")
def scores(player_id: int):
    require_player(player_id)
    rows = select("SELECT score, played_at FROM game_scores WHERE player_id = ? ORDER BY rowid", (player_id,))
    return {"scores": [dict(row) for row in rows]}


@api_app.post("/players/{player_id}/scores")
def save_score(player_id: int, result: ScoreInput):
    require_player(player_id)
    execute(
        "INSERT INTO game_scores (session_id, player_id, score) VALUES (?, ?, ?) "
        "ON CONFLICT(session_id) DO NOTHING",
        (result.session_id, player_id, result.score),
    )
    saved = select_one("SELECT player_id, score FROM game_scores WHERE session_id = ?", (result.session_id,))
    if saved["player_id"] != player_id or saved["score"] != result.score:
        raise HTTPException(409, "Session already recorded")
    return scores(player_id)
