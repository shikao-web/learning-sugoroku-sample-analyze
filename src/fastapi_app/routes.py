from datetime import datetime

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from src.database.db import execute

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
