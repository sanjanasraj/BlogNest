
from flask import Blueprint, request, jsonify, session
from config import get_db_connection

comments = Blueprint("comments", __name__)


# Get all comments for a post
@comments.route("/posts/<int:post_id>/comments", methods=["GET"])
def get_comments(post_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT c.id, c.post_id, c.user_id, c.content,
               u.username, c.created_at
        FROM comments c
        JOIN users u ON c.user_id = u.id
        WHERE c.post_id = %s
        ORDER BY c.created_at ASC
    """, (post_id,))

    rows = cursor.fetchall()

    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "post_id": row[1],
            "user_id": row[2],
            "content": row[3],
            "username": row[4],
            "created_at": row[5].isoformat() if row[5] else None
        })

    cursor.close()
    conn.close()

    return jsonify(result)


# Add a comment
@comments.route("/posts/<int:post_id>/comments", methods=["POST"])
def add_comment(post_id):
    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    data = request.get_json(silent=True) or {}
    content = (data.get("content") or "").strip()

    if not content:
        return jsonify({"error": "Comment cannot be empty"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM posts WHERE id = %s",
        (post_id,)
    )

    if not cursor.fetchone():
        cursor.close()
        conn.close()
        return jsonify({"error": "Post not found"}), 404

    cursor.execute("""
        INSERT INTO comments (post_id, user_id, content)
        VALUES (%s, %s, %s)
        RETURNING id
    """, (post_id, session["user_id"], content))

    comment_id = cursor.fetchone()[0]

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({
        "message": "Comment added successfully!",
        "comment_id": comment_id
    }), 201


# Edit your own comment
@comments.route("/<int:comment_id>", methods=["PUT"])
def update_comment(comment_id):
    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    data = request.get_json(silent=True) or {}
    content = (data.get("content") or "").strip()

    if not content:
        return jsonify({"error": "Comment cannot be empty"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id FROM comments WHERE id = %s",
        (comment_id,)
    )

    comment = cursor.fetchone()

    if not comment:
        cursor.close()
        conn.close()
        return jsonify({"error": "Comment not found"}), 404

    if comment[0] != session["user_id"]:
        cursor.close()
        conn.close()
        return jsonify({"error": "You cannot edit this comment"}), 403

    cursor.execute(
        "UPDATE comments SET content = %s WHERE id = %s",
        (content, comment_id)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Comment updated successfully!"})


# Delete your own comment
@comments.route("/<int:comment_id>", methods=["DELETE"])
def delete_comment(comment_id):
    if "user_id" not in session:
        return jsonify({"error": "Please login first"}), 401

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id FROM comments WHERE id = %s",
        (comment_id,)
    )

    comment = cursor.fetchone()

    if not comment:
        cursor.close()
        conn.close()
        return jsonify({"error": "Comment not found"}), 404

    if comment[0] != session["user_id"]:
        cursor.close()
        conn.close()
        return jsonify({"error": "You cannot delete this comment"}), 403

    cursor.execute(
        "DELETE FROM comments WHERE id = %s",
        (comment_id,)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Comment deleted successfully!"})
