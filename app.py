from flask import Flask, render_template, request
import os

app = Flask(__name__)

# sample users (for practice only)
users = {
    "admin": "password123",
    "user": "mypassword"
}

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    if username in users and users[username] == password:
        return f"Welcome, {username}!"
    else:
        return "Invalid username or password."

# IMPORTANT for Render deployment
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)