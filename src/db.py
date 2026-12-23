from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "students.db"

def connect():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def initialize_database():
    with connect() as connection:
        connection.executescript((ROOT / "sql" / "schema.sql").read_text(encoding="utf-8"))
        connection.executescript((ROOT / "sql" / "seed.sql").read_text(encoding="utf-8"))

if __name__ == "__main__":
    initialize_database()
    print(f"Database ready: {DB_PATH}")
