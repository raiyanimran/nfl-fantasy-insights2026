"""Load the project CSV into a local SQLite database; no third-party packages required."""
import csv
import sqlite3
from pathlib import Path

folder = Path(__file__).parent
csv_path = folder / "data" / "2026_top50_through_week13.csv"
connection = sqlite3.connect(folder / "fantasy_2026.sqlite")
with open(csv_path, newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
columns = list(rows[0])
connection.execute("DROP TABLE IF EXISTS player_stats")
column_types = ["TEXT" if col in ("player", "team", "position") else "REAL" for col in columns]
connection.execute("CREATE TABLE player_stats (" + ", ".join(
    f"{column} {data_type}" for column, data_type in zip(columns, column_types)) + ")")
placeholders = ", ".join("?" for _ in columns)
connection.executemany("INSERT INTO player_stats VALUES (" + placeholders + ")",
                       [[row[col] for col in columns] for row in rows])
connection.commit()
connection.close()
print(f"Loaded {len(rows)} real 2026 player season totals into fantasy_2026.sqlite")
