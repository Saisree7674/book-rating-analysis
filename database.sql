-- =====================================
-- Book Rating Analysis Database
-- =====================================

DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS books;
DROP TABLE IF EXISTS reviews;

-- ==========================
-- USERS TABLE
-- ==========================

CREATE TABLE users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL,

    email TEXT UNIQUE NOT NULL,

    password TEXT NOT NULL
);

-- ==========================
-- BOOKS TABLE
-- ==========================

CREATE TABLE books (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    title TEXT NOT NULL,

    author TEXT NOT NULL,

    genre TEXT,

    year INTEGER,

    description TEXT,

    image TEXT
);

-- ==========================
-- REVIEWS TABLE
-- ==========================

CREATE TABLE reviews (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    book_id INTEGER,

    user_id INTEGER,

    rating INTEGER,

    review TEXT,

    review_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(book_id) REFERENCES books(id),

    FOREIGN KEY(user_id) REFERENCES users(id)
);

-- ==========================
-- SAMPLE BOOKS
-- ==========================

INSERT INTO books
(title,author,genre,year,description,image)

VALUES

('1984',
'George Orwell',
'Fiction',
1949,
'Dystopian novel',
''),

('The Great Gatsby',
'F. Scott Fitzgerald',
'Classic',
1925,
'American Classic',
''),

('Harry Potter',
'J. K. Rowling',
'Fantasy',
1997,
'Fantasy Novel',
''),

('The Hobbit',
'J. R. R. Tolkien',
'Fantasy',
1937,
'Adventure Novel',
''),

('The Alchemist',
'Paulo Coelho',
'Fiction',
1988,
'Inspirational Novel',
''),

('Pride and Prejudice',
'Jane Austen',
'Romance',
1813,
'Classic Romance',
''),

('The Da Vinci Code',
'Dan Brown',
'Mystery',
2003,
'Mystery Thriller',
''),

('The Kite Runner',
'Khaled Hosseini',
'Drama',
2003,
'Emotional Fiction',
''),

('Life of Pi',
'Yann Martel',
'Adventure',
2001,
'Adventure Story',
''),

('The Book Thief',
'Markus Zusak',
'Historical',
2005,
'Historical Fiction',
'');