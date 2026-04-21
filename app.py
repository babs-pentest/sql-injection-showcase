import bcrypt
from dotenv import load_dotenv
from flask_bootstrap import Bootstrap5
from flask import Flask, render_template, url_for, request
import os
import sqlite3

load_dotenv()
# Database connection
connection = sqlite3.connect('app.db')
cursor = connection.cursor()

# Creating the user's table
cursor.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, "
               "username varchar(250) NOT NULL UNIQUE, "
               "password varchar(250) NOT NULL)")

# Creating product table
cursor.execute("CREATE TABLE IF NOT EXISTS products(product_id INTEGER PRIMARY KEY, "
               "name varchar(250) Not NULL UNIQUE, "
               "price FLOAT NOT NULL)")

admin_password = os.getenv('ADMIN_PASSWORD')
user1_password = os.getenv('USER1_PASSWORD')
user2_password = os.getenv("USER2_PASSWORD")
def gen_hashedpassword(passwd):
    password = passwd.encode('utf-8')
    hashed_password = bcrypt.hashpw(password, bcrypt.gensalt())
    return hashed_password

users = [
    ("admin", f"{gen_hashedpassword(admin_password).decode('utf-8')}"),
    ('user1', f"{gen_hashedpassword(user1_password).decode('utf-8')}"),
    ('user2', f"{gen_hashedpassword(user2_password).decode('utf-8')}")
]
products = [
    ("Laptop", 999.99), ("Phone", 499.99), ("Tablet", 299.99),("Monitor", 199.99),
    ("Keyboard", 49.99), ("Mouse", 29.99), ("Headphones", 79.99), ("Webcam", 59.99),
    ("Laptop Stand", 39.99), ("USB Hub", 29.99), ("SSD 1TB", 89.99), ("Gaming Chair", 299.99),
    ("Mechanical Keyboard", 129.99), ("4K Monitor", 399.99), ("Wireless Charger", 34.99),
    ("Smartwatch", 199.99),("Bluetooth Speaker", 59.99), ("Graphics Card", 499.99),
    ("RAM 16GB", 69.99),("Microphone", 89.99)
]

cursor.executemany("INSERT OR IGNORE INTO users(username, password) VALUES(?, ?)", users)
cursor.executemany("INSERT OR IGNORE INTO products(name, price) VALUES(?, ?)", products)
connection.commit()
connection.close()
app = Flask(__name__)
bootstrap = Bootstrap5(app)

@app.route('/')
def homepage():
    return render_template('index.html')

@app.route('/secure_login', methods=['GET', 'POST'])
def secure_login():
    new_connection = sqlite3.connect("app.db")
    new_cursor = new_connection.cursor()
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        stmt = "SELECT password FROM users WHERE username = ?"
        result = new_cursor.execute(stmt, (username,)).fetchone()
        if result == None:
            return render_template("failed.html")

        else:
            hashed_password = result[0]
            if bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8')):
                return render_template("success.html", show_credentials=False, secure=True)
            else:
                return render_template("failed.html")

    return  render_template("secure_login.html")

@app.route("/insecure_login", methods=['GET', 'POST'])
def insecure_login():
    new_connection = sqlite3.connect('app.db')
    new_cursor = new_connection.cursor()
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        stmt = (f"SELECT id FROM users WHERE "
                          f"username = '{username}' AND "
                          f"password = '{password}'")
        result = new_cursor.execute(stmt)
        if result.fetchone() == None:
            return render_template('failed.html')
        else:
            return render_template('success.html', user=username, admin_password=admin_password, show_credentials=True, secure=False)
    new_connection.close()
    return render_template("insecure_login.html")

@app.route("/secure_search", methods=['GET', 'POST'])
def secure_search():
    new_connection = sqlite3.connect('app.db')
    new_cursor = new_connection.cursor()
    if request.method == 'POST':
        product_name = f"%{request.form.get('product_name')}%"
        stmt = "SELECT * FROM products WHERE name LIKE ? "
        results = new_cursor.execute(stmt,(product_name,)).fetchall()
        return render_template("product_result.html", results=results)
    return render_template("product_search.html", action=url_for('secure_search'))

@app.route("/insecure_search", methods=['GET', 'POST'])
def insecure_search():
    new_connection = sqlite3.connect('app.db')
    new_cursor = new_connection.cursor()
    if request.method == "POST":
        product_name = request.form.get('product_name')
        stmt = f"SELECT * FROM products WHERE name LIKE '%{product_name}%'"
        results = new_cursor.execute(stmt).fetchall()
        return render_template('product_result.html', results=results)
    new_connection.close()
    return render_template("product_search.html", action=url_for('insecure_search'))
    
    
if __name__ == '__main__':
    app.run(debug=False)