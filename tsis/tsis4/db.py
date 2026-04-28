import psycopg2
from config import DB_CONFIG

class Database:
    def __init__(self):
        self.conn = psycopg2.connect(**DB_CONFIG)
        self.cur = self.conn.cursor()
        self.init_db()

    def init_db(self):
        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS players (
            id SERIAL PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL
        );
        """)

        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS game_sessions (
            id SERIAL PRIMARY KEY,
            player_id INTEGER REFERENCES players(id),
            score INTEGER NOT NULL,
            level_reached INTEGER NOT NULL,
            played_at TIMESTAMP DEFAULT NOW()
        );
        """)
        self.conn.commit()

    def get_or_create_player(self, username):
        self.cur.execute("SELECT id FROM players WHERE username=%s", (username,))
        res = self.cur.fetchone()
        if res:
            return res[0]

        self.cur.execute(
            "INSERT INTO players(username) VALUES(%s) RETURNING id",
            (username,)
        )
        self.conn.commit()
        return self.cur.fetchone()[0]

    def save_game(self, player_id, score, level):
        self.cur.execute("""
            INSERT INTO game_sessions(player_id, score, level_reached)
            VALUES(%s,%s,%s)
        """, (player_id, score, level))
        self.conn.commit()

    def get_top(self, limit=10):
        self.cur.execute("""
        SELECT p.username, g.score, g.level_reached, g.played_at
        FROM game_sessions g
        JOIN players p ON p.id = g.player_id
        ORDER BY g.score DESC
        LIMIT %s
        """, (limit,))
        return self.cur.fetchall()

    # ⭐ ЖАҢА: личный рекорд
    def get_best_score(self, player_id):
        self.cur.execute("""
        SELECT MAX(score) FROM game_sessions
        WHERE player_id=%s
        """, (player_id,))
        return self.cur.fetchone()[0] or 0