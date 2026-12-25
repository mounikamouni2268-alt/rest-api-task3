from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def db():
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = db()
    conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, email TEXT NOT NULL)')
    conn.commit(); conn.close()

@app.route('/')
def home():
    return jsonify({"message": "REST API is running"})

@app.route('/users', methods=['GET'])
def get_users():
    conn = db(); rows = conn.execute('SELECT * FROM users').fetchall(); conn.close()
    return jsonify([dict(r) for r in rows])

@app.route('/users/<int:id>', methods=['GET'])
def get_user(id):
    conn = db(); row = conn.execute('SELECT * FROM users WHERE id=?', (id,)).fetchone(); conn.close()
    if not row: return jsonify({"error": "User not found"}), 404
    return jsonify(dict(row))

@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or not data.get('name') or not data.get('email'):
        return jsonify({"error": "Name and email required"}), 400
    conn = db(); cur = conn.execute('INSERT INTO users (name,email) VALUES (?,?)', (data['name'], data['email']))
    conn.commit(); new_id = cur.lastrowid; conn.close()
    return jsonify({"id": new_id, "name": data['name'], "email": data['email']}), 201

@app.route('/users/<int:id>', methods=['PUT'])
def update_user(id):
    data = request.get_json()
    conn = db(); conn.execute('UPDATE users SET name=?, email=? WHERE id=?', (data.get('name'), data.get('email'), id))
    conn.commit(); conn.close()
    return jsonify({"message": "User updated"})

@app.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    conn = db(); conn.execute('DELETE FROM users WHERE id=?', (id,)); conn.commit(); conn.close()
    return jsonify({"message": "User deleted"})

if __name__ == '__main__':
    init_db()
    app.run(debug=True)