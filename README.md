# 🚀 Flask Authentication System

A lightweight, secure, and visually elegant Login and Signup application built with Python and Flask. This project features a dual-page authentication flow with strict password validation and a modern "Welcome Dashboard" inspired by professional corporate landing pages.

## ✨ Features

- **User Registration:**  New users can sign up with a username, email, and password.
- **Secure Authentication:** Validates user credentials against an SQLite database.
- **Password Validation:** Enforces security rules (minimum 8 characters, at least one uppercase letter, and one number).
- **Session Management:** Uses Flask Sessions to protect the Welcome Page from unauthorized access.
- **Modern Welcome Page:** A professional dashboard with a navigation bar, wave-pattern background, and logout functionality.
- **Error Handling:** Real-time "Flash" messages for incorrect passwords, existing emails, or mismatched fields.

## 🛠️ Tech Stack

- **Backend:** Python 3.x, Flask 
- **Database:** SQLite3
- **Frontend:** HTML5, CSS3 (Modern Flexbox layout)
- **Logic:** Regular Expressions (Regex) for security validation

## ⚙️ Installation & Setup
1. **Clone the repository:**

>Bash

    git clone https://github.com/yourusername/flask-auth-app.git

2. **Install dependencies:**

>Bash

    pip install flask

3. **Run the application:**

>Bash

    python app.py

4. **Access in Browser:** Navigate to http://127.0.0.1:5000

## 🔐 Password Security Rules

  To ensure user security, the application requires:

1.  **Length:** At least 8 characters. 
2. **Complexity:** Must contain at least one Uppercase letter.
3. **Digits:** Must contain at least one Number.

# Screenshots

## Login page

<img width="1916" height="1019" alt="Image" src="https://github.com/user-attachments/assets/5a31304c-ebec-4947-9762-a6319a144088" />
## Welcome page

<img width="1916" height="1016" alt="Image" src="https://github.com/user-attachments/assets/6846394f-1c11-436c-a1d6-29011ed8752d" />
