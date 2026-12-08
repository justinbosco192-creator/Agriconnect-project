from flask import Flask, render_template, request, redirect, flash
import sqlite3
import os
from pathlib import Path
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = os.environ.get("AGRICONNECT_SECRET_KEY", "dev-only-change-me")

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = os.environ.get("DATABASE_PATH", str(BASE_DIR / "database.db"))
UPLOAD_FOLDER = os.environ.get(
    "UPLOAD_FOLDER", str(BASE_DIR / "static" / "uploads")
)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
Path(DATABASE_PATH).parent.mkdir(parents=True, exist_ok=True)

# Database Connection
def get_db():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# Create Database Table
with get_db() as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            farmer_name TEXT,
            phone TEXT,
            village TEXT,
            product_name TEXT,
            category TEXT,
            price REAL,
            quantity REAL,
            unit TEXT,
            image TEXT,
            description TEXT
        )
    """)


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Farmer Product Upload
@app.route("/upload", methods=["GET", "POST"])
def upload_product():

    if request.method == "POST":

        farmer = request.form["farmer_name"]
        phone = request.form["phone"]
        village = request.form["village"]
        product = request.form["product_name"]
        category = request.form["category"]
        price = request.form["price"]
        quantity = request.form["quantity"]
        unit = request.form["unit"]
        description = request.form["description"]

        file = request.files["image"]

        if not phone.isdigit() or len(phone) != 10:
            flash("Enter a valid 10-digit mobile number")
            return redirect("/")

        if not file or file.filename == "":
            flash("Please select a product image")
            return redirect("/")

        allowed = {"png", "jpg", "jpeg", "webp"}

        extension = file.filename.rsplit(".", 1)[-1].lower()

        if extension not in allowed:
            flash("Only PNG, JPG and WEBP images are allowed")
            return redirect("/")

        filename = secure_filename(file.filename)

        filename = str(os.urandom(8).hex()) + "_" + filename

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"], filename
        )

        file.save(filepath)

        with get_db() as conn:
            conn.execute("""
                INSERT INTO products
                (farmer_name, phone, village, product_name,
                category, price, quantity, unit, image, description)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                farmer, phone, village, product,
                category, price, quantity, unit,
                filename, description
            ))

        flash("Product uploaded successfully!")
        return redirect("/upload")

    return render_template("upload_product.html")


# View Uploaded Products
@app.route("/my-products", methods=["GET", "POST"])
def my_products():

    products = []

    if request.method == "POST":

        phone = request.form["phone"]

        with get_db() as conn:
            products = conn.execute(
                "SELECT * FROM products WHERE phone = ?",
                (phone,)
            ).fetchall()

    return render_template(
        "my_products.html",
        products=products
    )


if __name__ == "__main__":
    app.run(debug=os.environ.get("AGRICONNECT_DEBUG") == "1")