import sqlite3

DATABASE = "book_rating.db"


def create_database():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    # -------------------------
    # USERS TABLE
    # -------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        email TEXT UNIQUE NOT NULL,

        password TEXT NOT NULL

    )
    """)

    # -------------------------
    # BOOKS TABLE
    # -------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        title TEXT NOT NULL,

        author TEXT NOT NULL,

        genre TEXT,

        year INTEGER,

        description TEXT,

        image TEXT

    )
    """)

    # -------------------------
    # REVIEWS TABLE
    # -------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reviews(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        book_id INTEGER,

        user_id INTEGER,

        rating INTEGER,

        review TEXT,

        review_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(book_id) REFERENCES books(id),

        FOREIGN KEY(user_id) REFERENCES users(id)

    )
    """)

    conn.commit()
    conn.close()

    print("Database Created Successfully")


# -----------------------------
# Insert Sample Books
# -----------------------------

def insert_books():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    books = [

        ("1984","George Orwell","Fiction",1949,"Dystopian Novel",""),

        ("Harry Potter","J.K. Rowling","Fantasy",1997,"Fantasy Story",""),

        ("The Hobbit","J.R.R. Tolkien","Fantasy",1937,"Adventure Story",""),

        ("The Alchemist","Paulo Coelho","Fiction",1988,"Inspirational Book",""),

        ("Life of Pi","Yann Martel","Adventure",2001,"Adventure Novel",""),

        ("The Great Gatsby","F. Scott Fitzgerald","Classic",1925,"Classic Novel",""),

        ("The Kite Runner","Khaled Hosseini","Drama",2003,"Drama Novel",""),

        ("The Book Thief","Markus Zusak","Historical",2005,"Historical Fiction",""),

        ("Pride and Prejudice","Jane Austen","Romance",1813,"Classic Romance",""),

        ("The Da Vinci Code","Dan Brown","Mystery",2003,"Mystery Thriller","")

    ]

    cursor.executemany("""

    INSERT INTO books

    (title,author,genre,year,description,image)

    VALUES(?,?,?,?,?,?)

    """, books)

    conn.commit()

    conn.close()

    print("Books Inserted Successfully")


# -------------------------
# MAIN
# -------------------------

if __name__ == "__main__":

    create_database()

    insert_books()

    print("Setup Completed Successfully")