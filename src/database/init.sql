-- Create the gameplay log table if it does not exist.
CREATE TABLE IF NOT EXISTS gameplay_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at DATETIME NOT NULL,
    anonymous_id TEXT NOT NULL,
    game_level INTEGER NOT NULL,
    concept_difficulty REAL NOT NULL,
    score_delta REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS players (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS game_scores (
    session_id TEXT PRIMARY KEY,
    player_id INTEGER NOT NULL REFERENCES players(id),
    score INTEGER NOT NULL,
    played_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS game_scores_player ON game_scores(player_id);
