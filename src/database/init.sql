-- Create the gameplay log table if it does not exist.
CREATE TABLE IF NOT EXISTS gameplay_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at DATETIME NOT NULL,
    anonymous_id TEXT NOT NULL,
    game_level INTEGER NOT NULL,
    concept_difficulty REAL NOT NULL,
    score_delta REAL NOT NULL
);
