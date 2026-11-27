
from flask import Blueprint, request, jsonify, session
from config import get_db_connection

posts = Blueprint("posts", __name__)


# Get all blog posts
@posts.route("/", methods=["GET"])
def get_posts():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT p.id, p.title, p.content, p.user_id,
               u.username, p.created_at, p.updated_at
        FROM posts p
        JOIN users u ON p.user_id = u.id
        ORDER BY p.created_at DESC
    """)

    rows = cursor.fetchall()

    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "title": row[1],
            "content": row[2],
            "user_id": row[3],
            "username": row[4],
            "created_at": row[5].isoformat() if row[5] else None,
            "updated_at": row[6].isoformat() if row[6] else None
        })

    cursor.close()
    conn.close()

    return jsonify(result)


# Get one blog post
@posts.route("/<int:post_id>", methods=["GET"])
def get_post(post_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT p.id, p.title, p.content, p.user_id,
               u.username, p.created_at, p.updated_at
        FROM posts p
        JOIN users u ON p.user_id = u.id
        WHERE p.id = %s
    """, (post_id,))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if not row:
        return jsonify({"error": "Post not found"}), 404

    return jsonify({
        "id": row[0],
        "title": row[1],
        "content": row[2],
        "user_id": row[3],
        "username": row[4],
        "created_at": row[5].isoformat() if row[5] else None,
        "updated_at": row[6].isoformat() if row[6] else None
    })


# Create a blog post
@posts.route("/", methods=["POST"])
def create_post():
    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    data = request.get_json(silent=True) or {}

    title = (data.get("title") or "").strip()
    content = (data.get("content") or "").strip()

    if not title or not content:
        return jsonify({"error": "Title and content are required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO posts (user_id, title, content)
        VALUES (%s, %s, %s)
        RETURNING id
    """, (session["user_id"], title, content))

    post_id = cursor.fetchone()[0]

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({
        "message": "Post created successfully!",
        "post_id": post_id
    }), 201


# Update a blog post
@posts.route("/<int:post_id>", methods=["PUT"])
def update_post(post_id):
    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    data = request.get_json(silent=True) or {}

    title = (data.get("title") or "").strip()
    content = (data.get("content") or "").strip()

    if not title or not content:
        return jsonify({"error": "Title and content are required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id FROM posts WHERE id = %s",
        (post_id,)
    )

    post = cursor.fetchone()

    if not post:
        cursor.close()
        conn.close()
        return jsonify({"error": "Post not found"}), 404

    if post[0] != session["user_id"]:
        cursor.close()
        conn.close()
        return jsonify({"error": "You cannot edit this post"}), 403

    cursor.execute("""
        UPDATE posts
        SET title = %s, content = %s, updated_at = CURRENT_TIMESTAMP
        WHERE id = %s
    """, (title, content, post_id))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Post updated successfully!"})


# Delete a blog post
@posts.route("/<int:post_id>", methods=["DELETE"])
def delete_post(post_id):
    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id FROM posts WHERE id = %s",
        (post_id,)
    )

    post = cursor.fetchone()

    if not post:
        cursor.close()
        conn.close()
        return jsonify({"error": "Post not found"}), 404

    if post[0] != session["user_id"]:
        cursor.close()
        conn.close()
        return jsonify({"error": "You cannot delete this post"}), 403

    cursor.execute(
        "DELETE FROM posts WHERE id = %s",
        (post_id,)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Post deleted successfully!"})
