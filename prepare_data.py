"""Prepare and validate the collected CSV file."""
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "data_processing" / "bookstore_inventory.csv"

REQUIRED_COLUMNS = {
    "book_id", "title", "author", "genre", "price", "stock", "published_year"
}

def load_and_validate():
    with INPUT_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if not REQUIRED_COLUMNS.issubset(reader.fieldnames or []):
            raise ValueError("The CSV file is missing required columns.")

        records = []
        for row in reader:
            records.append({
                "book_id": int(row["book_id"]),
                "title": row["title"].strip(),
                "author": row["author"].strip(),
                "genre": row["genre"].strip(),
                "price": float(row["price"]),
                "stock": int(row["stock"]),
                "published_year": int(row["published_year"]),
            })

    if not records:
        raise ValueError("The dataset is empty.")
    if len({record["book_id"] for record in records}) != len(records):
        raise ValueError("Book IDs must be unique.")
    return records

if __name__ == "__main__":
    data = load_and_validate()
    print(f"Validated {len(data)} records.")
