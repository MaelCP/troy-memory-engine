import sqlite3
import os
from datetime import datetime

_DEFAULT_DB = os.path.join(os.path.dirname(__file__), "..", "data", "troy_memory.db")

CREATE_RESULTS = """
CREATE TABLE IF NOT EXISTS results (
    url        TEXT PRIMARY KEY,
    text       TEXT NOT NULL,
    score      INTEGER NOT NULL DEFAULT 0,
    source     TEXT NOT NULL,
    scope      TEXT NOT NULL,
    scraped_at TEXT NOT NULL
)
"""

CREATE_ANALYSES = """
CREATE TABLE IF NOT EXISTS troy_analyses (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    title       TEXT NOT NULL,
    scope       TEXT NOT NULL,
    pain_score  INTEGER,
    skill_match INTEGER,
    som_class   TEXT,
    status      TEXT NOT NULL DEFAULT 'pending',
    notes       TEXT,
    analysed_at TEXT NOT NULL
)
"""


class TroyMemory:
    def __init__(self, db_path: str = None):
        self._db_path = os.path.abspath(db_path or _DEFAULT_DB)
        os.makedirs(os.path.dirname(self._db_path), exist_ok=True)
        self._init_db()

    def _connect(self):
        conn = sqlite3.connect(self._db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self):
        with self._connect() as conn:
            conn.execute(CREATE_RESULTS)
            conn.execute(CREATE_ANALYSES)

    # --- Bot-side ---

    def seen_url(self, url: str) -> bool:
        with self._connect() as conn:
            row = conn.execute("SELECT 1 FROM results WHERE url = ?", (url,)).fetchone()
        return row is not None

    def save_results(self, results: list[dict]) -> int:
        inserted = 0
        with self._connect() as conn:
            for r in results:
                try:
                    conn.execute(
                        "INSERT INTO results (url, text, score, source, scope, scraped_at) VALUES (?,?,?,?,?,?)",
                        (r["url"], r["text"], r["score"], r["source"], r["scope"], r["scraped_at"]),
                    )
                    inserted += 1
                except sqlite3.IntegrityError:
                    pass
        return inserted

    def get_results(self, scope: str) -> list[dict]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT url, text, score, source, scope, scraped_at FROM results WHERE scope = ?", (scope,)
            ).fetchall()
        return [dict(r) for r in rows]

    # --- Skill-side ---

    def get_analyses(self, scope: str | None = None) -> list[dict]:
        query = "SELECT * FROM troy_analyses"
        params: tuple = ()
        if scope:
            query += " WHERE scope = ?"
            params = (scope,)
        with self._connect() as conn:
            rows = conn.execute(query, params).fetchall()
        return [dict(r) for r in rows]

    def save_analysis(self, analysis: dict) -> int:
        with self._connect() as conn:
            cur = conn.execute(
                """INSERT INTO troy_analyses
                   (title, scope, pain_score, skill_match, som_class, status, notes, analysed_at)
                   VALUES (?,?,?,?,?,?,?,?)""",
                (
                    analysis["title"],
                    analysis["scope"],
                    analysis.get("pain_score"),
                    analysis.get("skill_match"),
                    analysis.get("som_class"),
                    analysis.get("status", "pending"),
                    analysis.get("notes"),
                    analysis["analysed_at"],
                ),
            )
        return cur.lastrowid

    def update_status(self, id: int, status: str):
        with self._connect() as conn:
            conn.execute("UPDATE troy_analyses SET status = ? WHERE id = ?", (status, id))


def main():
    import argparse
    import json

    parser = argparse.ArgumentParser(description="TroyMemory CLI")
    parser.add_argument("--db", default=None, help="Chemin vers la DB SQLite")
    parser.add_argument("--list-analyses", action="store_true")
    parser.add_argument("--scope", default=None)
    parser.add_argument("--save-analysis", action="store_true")
    parser.add_argument("--title")
    parser.add_argument("--pain-score", type=int, dest="pain_score")
    parser.add_argument("--skill-match", type=int, dest="skill_match")
    parser.add_argument("--som-class", dest="som_class")
    parser.add_argument("--status", default="pending")
    parser.add_argument("--notes", default="")
    parser.add_argument("--update-status", action="store_true")
    parser.add_argument("--id", type=int, dest="analysis_id")

    args = parser.parse_args()
    mem = TroyMemory(db_path=args.db)

    if args.list_analyses:
        print(json.dumps(mem.get_analyses(scope=args.scope), ensure_ascii=False, indent=2))

    elif args.save_analysis:
        analysis = {
            "title": args.title,
            "scope": args.scope,
            "pain_score": args.pain_score,
            "skill_match": args.skill_match,
            "som_class": args.som_class,
            "status": args.status,
            "notes": args.notes,
            "analysed_at": datetime.utcnow().isoformat(),
        }
        id_ = mem.save_analysis(analysis)
        print(json.dumps({"id": id_}, ensure_ascii=False))

    elif args.update_status:
        mem.update_status(args.analysis_id, args.status)
        print(json.dumps({"ok": True}))


if __name__ == "__main__":
    main()
