"""
Collect the project dataset.
The records are fictional sample bookstore inventory data created for this project.
No personal or copyrighted customer data is used.
"""
import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_FILE = PROJECT_ROOT / "data_processing" / "bookstore_inventory.csv"

BOOKS = [
    [1, "The Silent Patient", "Alex Michaelides", "Thriller", 18.99, 12, 2019],
    [2, "Atomic Habits", "James Clear", "Self-help", 21.50, 20, 2018],
    [3, "The Hobbit", "J.R.R. Tolkien", "Fantasy", 16.99, 8, 1937],
    [4, "Educated", "Tara Westover", "Memoir", 19.25, 10, 2018],
    [5, "The Alchemist", "Paulo Coelho", "Fiction", 15.75, 15, 1988],
    [6, "Becoming", "Michelle Obama", "Memoir", 22.00, 7, 2018],
    [7, "It Ends with Us", "Colleen Hoover", "Romance", 17.99, 14, 2016],
    [8, "Dune", "Frank Herbert", "Science Fiction", 20.49, 9, 1965],
    [9, "The Book Thief", "Markus Zusak", "Historical Fiction", 18.25, 6, 2005],
    [10, "Sapiens", "Yuval Noah Harari", "History", 23.99, 11, 2011],
    [11, "The Great Gatsby", "F. Scott Fitzgerald", "Classic", 12.99, 18, 1925],
    [12, "Where the Crawdads Sing", "Delia Owens", "Mystery", 18.50, 13, 2018],
    [13, "The Psychology of Money", "Morgan Housel", "Finance", 19.99, 16, 2020],
    [14, "Harry Potter and the Philosopher's Stone", "J.K. Rowling", "Fantasy", 17.50, 5, 1997],
    [15, "The Midnight Library", "Matt Haig", "Fiction", 16.25, 9, 2020],
    [16, "Deep Work", "Cal Newport", "Productivity", 20.00, 7, 2016],
    [17, "Pride and Prejudice", "Jane Austen", "Classic", 13.50, 12, 1813],
    [18, "The Martian", "Andy Weir", "Science Fiction", 18.75, 10, 2011],
    [19, "Think Again", "Adam Grant", "Psychology", 21.00, 8, 2021],
    [20, "The Kite Runner", "Khaled Hosseini", "Fiction", 17.25, 6, 2003],
]

def main():
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    headers = ["book_id", "title", "author", "genre", "price", "stock", "published_year"]
    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(headers)
        writer.writerows(BOOKS)
    print(f"Saved {len(BOOKS)} records to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
