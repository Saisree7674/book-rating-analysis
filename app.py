from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3

app = Flask(__name__)
app.secret_key = "book_rating_project"

DATABASE = "book_rating.db"


# -----------------------------
# Database Connection
# -----------------------------
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# -----------------------------
# Home Page
# -----------------------------
@app.route("/")
def home():
    db = get_db()
    books = db.execute("""
        SELECT b.id, b.title, b.author,
               IFNULL(AVG(r.rating),0) AS avg_rating
        FROM books b
        LEFT JOIN reviews r ON b.id = r.book_id
        GROUP BY b.id
        ORDER BY avg_rating DESC
    """).fetchall()
    db.close()

    return render_template("index.html", books=books)


# -----------------------------
# Register
# -----------------------------
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        db = get_db()

        db.execute(
            "INSERT INTO users(name,email,password) VALUES(?,?,?)",
            (name, email, password)
        )

        db.commit()
        db.close()

        flash("Registration Successful")
        return redirect("/login")

    return render_template("register.html")


# -----------------------------
# Login
# -----------------------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        db = get_db()

        user = db.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        ).fetchone()

        db.close()

        if user:
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]

            return redirect("/dashboard")

        flash("Invalid Login")

    return render_template("login.html")


# -----------------------------
# Dashboard
# -----------------------------
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db()

    books = db.execute("SELECT * FROM books").fetchall()

    db.close()

    return render_template(
        "dashboard.html",
        books=books
    )


# -----------------------------
# Book Details
# -----------------------------
@app.route("/book/<int:id>")
def book(id):

    db = get_db()

    book = db.execute(
        "SELECT * FROM books WHERE id=?",
        (id,)
    ).fetchone()

    reviews = db.execute("""
        SELECT reviews.*,users.name
        FROM reviews
        JOIN users
        ON reviews.user_id=users.id
        WHERE book_id=?
    """, (id,)).fetchall()

    db.close()

    return render_template(
        "book_details.html",
        book=book,
        reviews=reviews
    )


# -----------------------------
# Add Review
# -----------------------------
@app.route("/review/<int:id>", methods=["GET", "POST"])
def review(id):

    if "user_id" not in session:
        return redirect("/login")

    if request.method == "POST":

        rating = request.form["rating"]
        review = request.form["review"]

        db = get_db()

        db.execute("""
            INSERT INTO reviews
            (book_id,user_id,rating,review)
            VALUES(?,?,?,?)
        """,
        (
            id,
            session["user_id"],
            rating,
            review
        ))

        db.commit()
        db.close()

        flash("Review Added")

        return redirect(f"/book/{id}")

    return render_template(
        "review.html",
        book_id=id
    )


# -----------------------------
# Logout
# -----------------------------
@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")

# -----------------------------
# Admin Dashboard
# -----------------------------
@app.route("/admin")
def admin():

    db = get_db()

    total_users = db.execute(
        "SELECT COUNT(*) FROM users"
    ).fetchone()[0]

    total_books = db.execute(
        "SELECT COUNT(*) FROM books"
    ).fetchone()[0]

    total_reviews = db.execute(
        "SELECT COUNT(*) FROM reviews"
    ).fetchone()[0]

    reviews = db.execute("""

    SELECT

    reviews.id,

    users.name,

    books.title,

    reviews.rating,

    reviews.review,

    reviews.review_date

    FROM reviews

    JOIN users

    ON reviews.user_id = users.id

    JOIN books

    ON reviews.book_id = books.id

    ORDER BY reviews.review_date DESC

    """).fetchall()

    db.close()

    return render_template(
        "admin.html",
        total_users=total_users,
        total_books=total_books,
        total_reviews=total_reviews,
        reviews=reviews
    )
# -----------------------------
# Run
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)