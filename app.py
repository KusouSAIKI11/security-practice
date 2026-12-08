from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return 'Welcome to Security Practice'

@app.route('/hello')
def hello():
    name = request.args.get('name', 'Student')
    return jsonify({'message': f'Hello {name}'})

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json(silent=True) or {}
    return jsonify({'username': data.get('username', ''), 'message': 'Demo login endpoint'})

if __name__ == '__main__':
    app.run(debug=False)
