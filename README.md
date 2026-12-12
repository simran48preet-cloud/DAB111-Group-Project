# Bookstore Inventory Website

## Project overview
This DAB111 project is a small bookstore inventory application. It uses Python to prepare sample data, SQLite to store the data, and Flask to show the records on a website.

## Dataset
The project uses 20 fictional sample bookstore records. The sample data was created for this course project and is stored in `data_processing/bookstore_inventory.csv` after running the collection script.

The dataset has seven variables:
- `book_id`: unique book number (integer)
- `title`: book name (text)
- `author`: author's name (text)
- `genre`: book category (text)
- `price`: price in Canadian dollars (real number)
- `stock`: copies available (integer)
- `published_year`: publication year (integer)

## Project folders
```text
Bookstore_Inventory_Project/
├── data_collection/
│   └── collect_data.py
├── data_processing/
│   └── prepare_data.py
├── database/
│   └── create_database.py
├── website/
│   ├── app.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── data.html
│   │   └── about.html
│   └── static/
│       └── style.css
├── README.md
└── requirements.txt
```

## Requirements
- Python 3.9 or newer
- Flask

SQLite and `sqlite3` are included with Python.

## How to run the project
Open a terminal in the main project folder and run these commands:

1. Install the required package:
   `pip install -r requirements.txt`

2. Create the CSV dataset:
   `python data_collection/collect_data.py`

3. Check and prepare the data:
   `python data_processing/prepare_data.py`

4. Create the SQLite database and insert the records:
   `python database/create_database.py`

5. Start the website:
   `python website/app.py`

6. Open the address shown in the terminal (normally `http://127.0.0.1:5000`).

## Website pages
- **Home:** shows a short introduction and record totals.
- **Data:** displays the book records and lets a user search by one selected column.
- **About:** explains the project, data source, and every variable.

## Database
The database file is created at `database/bookstore.db`. It contains one table named `books`.

## Notes
The database creation script drops and recreates the `books` table each time it runs. This keeps the sample data consistent when the setup steps are repeated.
