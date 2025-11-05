from flask import Flask, render_template, request, redirect, url_for, flash, g
import sqlite3
import os
import hashlib
import secrets

DATABASE = 'users.db'
app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(os.path.join(BASE_DIR, DATABASE))
    return db

def init_db():
    db = get_db()
    cursor = db.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        salt TEXT NOT NULL,
        password_hash TEXT NOT NULL
    )
    ''')
    db.commit()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def hash_password(password: str, salt: str) -> str:
    # Compute SHA-256 of (salt + password)
    h = hashlib.sha256()
    h.update((salt + password).encode('utf-8'))
    return h.hexdigest()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET','POST'])
def register():
    init_db()
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        if not username or not password:
            flash('Please provide username and password', 'warning')
            return redirect(url_for('register'))
        salt = secrets.token_hex(8)  # 16 hex chars = 8 bytes
        password_hash = hash_password(password, salt)
        db = get_db()
        cursor = db.cursor()
        try:
            cursor.execute('INSERT INTO users (username, salt, password_hash) VALUES (?, ?, ?)',
                           (username, salt, password_hash))
            db.commit()
            flash('Registration successful. You can now log in.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username already exists. Choose another.', 'danger')
            return redirect(url_for('register'))
    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
    init_db()
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        db = get_db()
        cursor = db.cursor()
        cursor.execute('SELECT salt, password_hash FROM users WHERE username = ?', (username,))
        row = cursor.fetchone()
        if not row:
            flash('Invalid username or password', 'danger')
            return redirect(url_for('login'))
        salt, stored_hash = row
        if hash_password(password, salt) == stored_hash:
            # simple session-free 'dashboard' by passing username
            return render_template('dashboard.html', username=username)
        else:
            flash('Invalid username or password', 'danger')
            return redirect(url_for('login'))
    return render_template('login.html')

@app.route('/admin')
def admin():
    init_db()
    db = get_db()
    cursor = db.cursor()
    cursor.execute('SELECT id, username, salt, password_hash FROM users ORDER BY id DESC')
    users = cursor.fetchall()
    return render_template('admin.html', users=users)

if __name__ == '__main__':
    # create DB if not exists
    if not os.path.exists(os.path.join(BASE_DIR, DATABASE)):
        with sqlite3.connect(os.path.join(BASE_DIR, DATABASE)) as conn:
            conn.execute('''
            CREATE TABLE users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                salt TEXT NOT NULL,
                password_hash TEXT NOT NULL
            )
            ''')
    app.run(debug=True)
