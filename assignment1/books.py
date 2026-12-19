import sqlite3
from pathlib import Path

import requests


API_URL = "https://openlibrary.org/search.json"


def main():
    response = requests.get(
        API_URL,
        params={
            "author": "tolkien",
            "fields": "key,title,author_name,first_publish_year",
            "limit": 5,
        },
        timeout=30,
    )
    response.raise_for_status()
    books = response.json()["docs"]

    with sqlite3.connect(Path(__file__).with_name("books.db")) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id TEXT PRIMARY KEY, title TEXT, author TEXT, publication_year INTEGER
            )
        """)
        connection.executemany(
            "INSERT OR REPLACE INTO books VALUES (?, ?, ?, ?)",
            [(book["key"], book["title"], ", ".join(book.get("author_name", [])),
              book.get("first_publish_year")) for book in books],
        )
        for title, author, year in connection.execute(
            "SELECT title, author, publication_year FROM books ORDER BY title"
        ):
            print(f"{title} | {author or 'Unknown'} | {year or 'Unknown'}")


if __name__ == "__main__":
    main()
