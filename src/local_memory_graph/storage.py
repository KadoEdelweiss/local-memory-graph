from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sqlite3

from .models import Note
from .text import keyword_list


SCHEMA = """
CREATE TABLE IF NOT EXISTS notes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  body TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE VIRTUAL TABLE IF NOT EXISTS notes_fts
USING fts5(title, body, content='notes', content_rowid='id');

CREATE TRIGGER IF NOT EXISTS notes_ai AFTER INSERT ON notes BEGIN
  INSERT INTO notes_fts(rowid, title, body) VALUES (new.id, new.title, new.body);
END;

CREATE TRIGGER IF NOT EXISTS notes_ad AFTER DELETE ON notes BEGIN
  INSERT INTO notes_fts(notes_fts, rowid, title, body) VALUES('delete', old.id, old.title, old.body);
END;

CREATE TRIGGER IF NOT EXISTS notes_au AFTER UPDATE ON notes BEGIN
  INSERT INTO notes_fts(notes_fts, rowid, title, body) VALUES('delete', old.id, old.title, old.body);
  INSERT INTO notes_fts(rowid, title, body) VALUES (new.id, new.title, new.body);
END;
"""


@dataclass
class Storage:
    db_path: Path

    def connect(self) -> sqlite3.Connection:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def init(self) -> None:
        with self.connect() as connection:
            connection.executescript(SCHEMA)

    def add_note(self, title: str, body: str) -> Note:
        with self.connect() as connection:
            cursor = connection.execute(
                "INSERT INTO notes(title, body) VALUES (?, ?)",
                (title.strip(), body.strip()),
            )
            note_id = int(cursor.lastrowid)
            row = connection.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
        return row_to_note(row)

    def list_notes(self) -> list[Note]:
        with self.connect() as connection:
            rows = connection.execute("SELECT * FROM notes ORDER BY updated_at DESC, id DESC").fetchall()
        return [row_to_note(row) for row in rows]

    def search(self, query: str) -> list[Note]:
        with self.connect() as connection:
            rows = connection.execute(
                """
                SELECT notes.*
                FROM notes_fts
                JOIN notes ON notes.id = notes_fts.rowid
                WHERE notes_fts MATCH ?
                ORDER BY bm25(notes_fts)
                """,
                (query,),
            ).fetchall()
        return [row_to_note(row) for row in rows]


def row_to_note(row: sqlite3.Row) -> Note:
    text = f"{row['title']} {row['body']}"
    return Note(
        id=row["id"],
        title=row["title"],
        body=row["body"],
        created_at=row["created_at"],
        updated_at=row["updated_at"],
        keywords=keyword_list(text),
    )
