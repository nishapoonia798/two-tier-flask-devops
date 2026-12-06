
import os

import pymysql
from dotenv import load_dotenv
from flask import Flask, jsonify, request, render_template

# Load environment variables
load_dotenv()

app = Flask(__name__)


# Connect to MySQL
def get_db_connection():
    return pymysql.connect(
        host=os.getenv('DB_HOST'),
        port=int(os.getenv('DB_PORT')),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_NAME'),
        cursorclass=pymysql.cursors.DictCursor
    )


# Home page
@app.route('/')
def home():
    return render_template('index.html')


# Health check
@app.route('/health')
def health():
    return {"status": "healthy"}, 200


# POST API: Add a message
@app.route('/messages', methods=['POST'])
def add_message():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON body is required"}), 400

    name = data.get('name')
    message = data.get('message')

    if not name or not message:
        return jsonify({"error": "Name and message are required"}), 400

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            sql = "INSERT INTO messages (name, message) VALUES (%s, %s)"
            cursor.execute(sql, (name, message))

        connection.commit()

        return jsonify({
            "status": "success",
            "message": "Message added successfully"
        }), 201

    finally:
        connection.close()


# GET API: Fetch all messages
@app.route('/messages', methods=['GET'])
def get_messages():
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM messages ORDER BY id DESC")
            messages = cursor.fetchall()

        return jsonify(messages), 200

    finally:
        connection.close()


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001, debug=True)
