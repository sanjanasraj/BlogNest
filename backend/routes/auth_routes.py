
from flask import Blueprint, request, jsonify, session
from flask_bcrypt import Bcrypt
from config import get_db_connection

auth = Blueprint("auth", __name__)
bcrypt = Bcrypt()

@auth.route("/register", methods=["POST"])
def register():
    data = request.json

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username or not email or not password:
        return jsonify({"error": "All fields are required"}), 400

    hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
            (username, email, hashed_password)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"message": "Registration successful!"}), 201

    except Exception:
        conn.rollback()
        conn.close()
        return jsonify({"error": "Email already exists or registration failed"}), 400


@auth.route("/login", methods=["POST"])
def login():
    data = request.json

    email = data.get("email")
    password = data.get("password")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, username, email, password FROM users WHERE email = %s",
        (email,)
    )

    user = cursor.fetchone()
    cursor.close()
    conn.close()

    if user and bcrypt.check_password_hash(user[3], password):
        session["user_id"] = user[0]

        return jsonify({
            "message": "Login successful!",
            "user": {
                "id": user[0],
                "username": user[1],
                "email": user[2]
            }
        })

    return jsonify({"error": "Invalid email or password"}), 401


@auth.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"message": "Logged out successfully!"})


@auth.route("/me", methods=["GET"])
def current_user():
    if "user_id" not in session:
        return jsonify({"error": "Not logged in"}), 401

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, username, email FROM users WHERE id = %s",
        (session["user_id"],)
    )

    user = cursor.fetchone()
    cursor.close()
    conn.close()

    if not user:
        session.clear()
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "id": user[0],
        "username": user[1],
        "email": user[2]
    })
