# 1. Added 'session' to the imports
from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3
import re

app = Flask(__name__)
app.secret_key = "secure_key_123"

def init_db():
    with sqlite3.connect('database.db') as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS users 
                      (id INTEGER PRIMARY KEY, 
                       username TEXT NOT NULL, 
                       email TEXT NOT NULL, 
                       password TEXT NOT NULL)''')

def is_password_strong(password):
    if len(password) < 8: return False
    if not re.search("[A-Z]", password): return False
    if not re.search("[0-9]", password): return False
    return True

@app.route('/')
def login_page():
    return render_template('login.html')

@app.route('/signup_page')
def signup_page():
    return render_template('signup.html')

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')
    
    with sqlite3.connect('database.db') as conn:
        cursor = conn.cursor()
        # Fetch the username so we can greet them
        cursor.execute("SELECT username FROM users WHERE email=? AND password=?", (email, password))
        user = cursor.fetchone()

    if user:
        # 2. FIX: Save username to session and redirect to the welcome page
        session['user'] = user[0] 
        return redirect(url_for('welcome_page'))
    else:
        flash("Please enter valid user id and password", "error")
        return redirect(url_for('login_page'))
    
@app.route('/welcome')
def welcome_page():
    # 3. FIX: Check if the user is actually logged in
    if 'user' in session:
        return render_template('welcome.html', username=session['user'])
    return redirect(url_for('login_page'))

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash("You have been logged out.", "success")
    return redirect(url_for('login_page'))

@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username')
    email = request.form.get('email')
    password = request.form.get('password')
    confirm = request.form.get('confirm_password')

    if password != confirm:
        flash("Passwords do not match!", "error")
        return redirect(url_for('signup_page'))
    
    if not is_password_strong(password):
        flash("Password must be 8+ chars with a Capital and a Number", "error")
        return redirect(url_for('signup_page'))

    try:
        with sqlite3.connect('database.db') as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT email FROM users WHERE email = ?", (email,))
            if cursor.fetchone():
                flash("Email already exists!", "error")
                return redirect(url_for('signup_page'))

            cursor.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)", 
                           (username, email, password))
            conn.commit()
            
        flash("Registration successful! Please login.", "success")
        return redirect(url_for('login_page'))
    except sqlite3.Error as e:
        flash(f"Database error: {e}", "error")
        return redirect(url_for('signup_page'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)