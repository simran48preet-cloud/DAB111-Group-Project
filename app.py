"""Flask website for viewing and searching bookstore inventory."""
import sqlite3
from pathlib import Path
from flask import Flask, render_template, request

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATABASE_FILE = PROJECT_ROOT / "database" / "bookstore.db"

app = Flask(__name__)

def get_connection():
    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row
    return connection

@app.route("/")
def home():
    with get_connection() as connection:
        total_books = connection.execute(
            "SELECT COUNT(*) FROM books"
        ).fetchone()[0]
        total_titles = connection.execute(
            "SELECT COUNT(DISTINCT title) FROM books"
        ).fetchone()[0]
    return render_template("index.html", total_books=total_books,
                           total_titles=total_titles)

@app.route("/data")
def data():
    column = request.args.get("column", "title")
    search_term = request.args.get("q", "").strip()
    allowed_columns = {
        "book_id", "title", "author", "genre",
        "price", "stock", "published_year"
    }
    if column not in allowed_columns:
        column = "title"

    query = "SELECT * FROM books"
    parameters = []
    if search_term:
        query += f" WHERE CAST({column} AS TEXT) LIKE ?"
        parameters.append(f"%{search_term}%")
    query += " ORDER BY book_id"

    with get_connection() as connection:
        books = connection.execute(query, parameters).fetchall()

    return render_template("data.html", books=books, column=column,
                           search_term=search_term)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    if not DATABASE_FILE.exists():
        raise FileNotFoundError(
            "Database not found. Run: python database/create_database.py"
        )
    app.run(debug=True)
