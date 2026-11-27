
import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { apiRequest } from "../api";

function PostDetails({ user }) {
    const { postId } = useParams();
    const navigate = useNavigate();

    const [post, setPost] = useState(null);
    const [comments, setComments] = useState([]);
    const [newComment, setNewComment] = useState("");
    const [error, setError] = useState("");

    const [editing, setEditing] = useState(false);
    const [editTitle, setEditTitle] = useState("");
    const [editContent, setEditContent] = useState("");

    async function loadPost() {
        try {
            const data = await apiRequest(`/api/posts/${postId}`);
            setPost(data);
            setEditTitle(data.title);
            setEditContent(data.content);
        } catch (err) {
            setError(err.message);
        }
    }

    async function loadComments() {
        try {
            const data = await apiRequest(
                `/api/posts/${postId}/comments`
            );
            setComments(data);
        } catch (err) {
            setError(err.message);
        }
    }

    useEffect(() => {
        loadPost();
        loadComments();
    }, [postId]);

    async function handleUpdate(e) {
        e.preventDefault();

        try {
            await apiRequest(`/api/posts/${postId}`, {
                method: "PUT",
                body: JSON.stringify({
                    title: editTitle,
                    content: editContent
                })
            });

            setEditing(false);
            loadPost();
        } catch (err) {
            setError(err.message);
        }
    }

    async function handleDelete() {
        if (!window.confirm("Are you sure you want to delete this post?")) {
            return;
        }

        try {
            await apiRequest(`/api/posts/${postId}`, {
                method: "DELETE"
            });

            navigate("/");
        } catch (err) {
            setError(err.message);
        }
    }

    async function handleAddComment(e) {
        e.preventDefault();

        try {
            await apiRequest(`/api/posts/${postId}/comments`, {
                method: "POST",
                body: JSON.stringify({ content: newComment })
            });

            setNewComment("");
            loadComments();
        } catch (err) {
            setError(err.message);
        }
    }

    async function handleEditComment(comment) {
        const updatedContent = window.prompt(
            "Edit your comment:",
            comment.content
        );

        if (updatedContent === null || !updatedContent.trim()) {
            return;
        }

        try {
            await apiRequest(`/api/${comment.id}`, {
                method: "PUT",
                body: JSON.stringify({ content: updatedContent })
            });

            loadComments();
        } catch (err) {
            setError(err.message);
        }
    }

    async function handleDeleteComment(commentId) {
        if (!window.confirm("Delete this comment?")) {
            return;
        }

        try {
            await apiRequest(`/api/${commentId}`, {
                method: "DELETE"
            });

            loadComments();
        } catch (err) {
            setError(err.message);
        }
    }

    if (!post) {
        return (
            <main className="details-page">
                {error ? <p className="error-message">{error}</p> : <p>Loading post...</p>}
            </main>
        );
    }

    const isAuthor = user && user.id === post.user_id;

    return (
        <main className="details-page">
            <article className="full-post">
                <p className="eyebrow">BLOGNEST STORY</p>

                {editing ? (
                    <form onSubmit={handleUpdate} className="edit-form">
                        <input
                            value={editTitle}
                            onChange={(e) => setEditTitle(e.target.value)}
                            required
                        />

                        <textarea
                            value={editContent}
                            onChange={(e) => setEditContent(e.target.value)}
                            required
                        />

                        <button type="submit">Save Changes</button>
                        <button
                            type="button"
                            className="secondary-btn"
                            onClick={() => setEditing(false)}
                        >
                            Cancel
                        </button>
                    </form>
                ) : (
                    <>
                        <h1>{post.title}</h1>
                        <p className="post-author">
                            Written by {post.username}
                        </p>
                        <div className="full-post-content">
                            {post.content}
                        </div>
                    </>
                )}

                {isAuthor && !editing && (
                    <div className="post-actions">
                        <button onClick={() => setEditing(true)}>
                            Edit Post
                        </button>
                        <button
                            className="delete-btn"
                            onClick={handleDelete}
                        >
                            Delete Post
                        </button>
                    </div>
                )}
            </article>

            <section className="comments-section">
                <h2>Comments ({comments.length})</h2>

                {user ? (
                    <form onSubmit={handleAddComment} className="comment-form">
                        <textarea
                            placeholder="Write your comment..."
                            value={newComment}
                            onChange={(e) => setNewComment(e.target.value)}
                            required
                        />
                        <button type="submit">Add Comment</button>
                    </form>
                ) : (
                    <p>Please login to add a comment.</p>
                )}

                {comments.map((comment) => (
                    <div className="comment-card" key={comment.id}>
                        <strong>{comment.username}</strong>
                        <p>{comment.content}</p>

                        {user && user.id === comment.user_id && (
                            <div className="comment-actions">
                                <button onClick={() => handleEditComment(comment)}>
                                    Edit
                                </button>
                                <button
                                    className="delete-btn"
                                    onClick={() => handleDeleteComment(comment.id)}
                                >
                                    Delete
                                </button>
                            </div>
                        )}
                    </div>
                ))}
            </section>

            {error && <p className="error-message">{error}</p>}
        </main>
    );
}

export default PostDetails;
