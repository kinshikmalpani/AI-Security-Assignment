import csv
import re
import sqlite3
from pathlib import Path


def read_users(csv_path):
    users = []
    with csv_path.open(newline="", encoding="utf-8") as file:
        for line, row in enumerate(csv.DictReader(file), start=2):
            name = row["name"].strip()
            email = row["email"].strip()

            try:
                age = int(row["age"])
            except ValueError:
                print(f"Skipping line {line}: age must be an integer.")
                continue

            valid_email = re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email)
            if not name or not valid_email or age < 0:
                print(f"Skipping line {line}: invalid name, email or age.")
                continue

            users.append((name, email, age))
    return users


def save_users(users, db_path):
    with sqlite3.connect(db_path) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                name TEXT NOT NULL,
                email TEXT PRIMARY KEY,
                age INTEGER NOT NULL
            )
        """)
        connection.executemany(
            "INSERT OR REPLACE INTO users (name, email, age) VALUES (?, ?, ?)", users
        )
    connection.close()


def main():
    folder = Path(__file__).parent
    users = read_users(folder / "users.csv")
    save_users(users, folder / "users.db")

    with sqlite3.connect(folder / "users.db") as connection:
        rows = connection.execute("SELECT name, email, age FROM users ORDER BY name")
        for name, email, age in rows:
            print(f"{name} | {email} | {age}")
    connection.close()


if __name__ == "__main__":
    main()
