
from flask import Flask, jsonify
from flask_cors import CORS
from config import get_db_connection
from routes.auth_routes import auth
from routes.post_routes import posts
from routes.comment_routes import comments
from init_db import create_tables

app = Flask(__name__)

import os

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "blognest-local-dev-key")
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "None"
app.config["SESSION_COOKIE_SECURE"] = True


CORS(
    app,
    origins=[
        "http://localhost:5173",
        "https://blog-nest-lime.vercel.app"
    ],
    supports_credentials=True
)
app.register_blueprint(auth, url_prefix="/api/auth")
app.register_blueprint(posts, url_prefix="/api/posts")
app.register_blueprint(comments, url_prefix="/api")

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to BlogNest API!",
        "status": "Running"
    })

@app.route("/api/init-db")
def initialize_database():
    try:
        create_tables()
        return jsonify({"message": "All tables created successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    
@app.route("/api/db-test")
def db_test():
    try:
        conn = get_db_connection()
        conn.close()

        return jsonify({
            "message": "Database connected successfully!"
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
