from flask import Flask, request, jsonify
import sqlite3
import hashlib

app = Flask(__name__)

# Vulnerability 1: Hardcoded secret
app.secret_key = "student-demo-secret"

@app.route('/')
def home():
    return 'Welcome to Security Practice'

# Vulnerability 2: Cross-Site Scripting (XSS)
@app.route('/hello')
def hello():
    name = request.args.get('name', 'Student')
    return '<h1>Hello ' + name + '</h1>'

# Vulnerability 3: SQL Injection
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json(silent=True) or {}
    username = data.get('username', '')

    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE users (username TEXT)')

    query = "SELECT * FROM users WHERE username = '" + username + "'"
    result = conn.execute(query).fetchall()

    conn.close()

    return jsonify({'result': result})

# Vulnerability 4: Weak Cryptographic Hash
@app.route('/hash')
def hash_demo():
    value = request.args.get('value', 'demo')
    result = hashlib.md5(value.encode()).hexdigest()
    return jsonify({'hash': result})

# Vulnerability 5: Debug Mode Enabled
if __name__ == '__main__':
    app.run(host='127.0.0.1', debug=True)