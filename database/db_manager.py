"""SQLite manager for app settings, history, and favorites."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from settings.app_config import DEFAULT_SETTINGS


class DatabaseManager:
    def __init__(self, db_path: str = "database/smarttools.db") -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def _initialize(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tool_name TEXT NOT NULL,
                    action TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    username TEXT PRIMARY KEY,
                    password TEXT NOT NULL
                )
                """
            )
            conn.execute(
                "INSERT OR IGNORE INTO users (username, password) VALUES ('admin', 'admin123')"
            )
            for key, value in DEFAULT_SETTINGS.items():
                conn.execute(
                    "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)",
                    (key, value),
                )

    def get_setting(self, key: str, default: str | None = None) -> str | None:
        with self._connect() as conn:
            row = conn.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
        return row[0] if row else default

    def set_setting(self, key: str, value: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO settings(key,value) VALUES(?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                (key, value),
            )

    def get_favorites(self) -> set[str]:
        raw = self.get_setting("favorites", "[]") or "[]"
        return set(json.loads(raw))

    def toggle_favorite(self, tool_name: str) -> set[str]:
        favorites = self.get_favorites()
        if tool_name in favorites:
            favorites.remove(tool_name)
        else:
            favorites.add(tool_name)
        self.set_setting("favorites", json.dumps(sorted(favorites)))
        return favorites

    def add_history(self, tool_name: str, action: str = "opened") -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO history (tool_name, action) VALUES (?, ?)",
                (tool_name, action),
            )

    def recent_history(self, limit: int = 10) -> list[tuple[Any, ...]]:
        with self._connect() as conn:
            return conn.execute(
                "SELECT tool_name, action, created_at FROM history ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()

    def verify_user(self, username: str, password: str) -> bool:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT 1 FROM users WHERE username=? AND password=?",
                (username, password),
            ).fetchone()
        return bool(row)
