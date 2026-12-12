"""Create the SQLite database and insert the prepared bookstore records."""
import sqlite3
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from data_processing.prepare_data import load_and_validate

DATABASE_FILE = PROJECT_ROOT / "database" / "bookstore.db"

def create_database():
    records = load_and_validate()
    DATABASE_FILE.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DATABASE_FILE) as connection:
        cursor = connection.cursor()
        cursor.execute("DROP TABLE IF EXISTS books")
        cursor.execute("""
            CREATE TABLE books (
                book_id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                genre TEXT NOT NULL,
                price REAL NOT NULL,
                stock INTEGER NOT NULL,
                published_year INTEGER NOT NULL
            )
        """)
        cursor.executemany("""
            INSERT INTO books
            (book_id, title, author, genre, price, stock, published_year)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, [
            (r["book_id"], r["title"], r["author"], r["genre"],
             r["price"], r["stock"], r["published_year"])
            for r in records
        ])
        connection.commit()
    print(f"Database created and {len(records)} books inserted.")

if __name__ == "__main__":
    create_database()
