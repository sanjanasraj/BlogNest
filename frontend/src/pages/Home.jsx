
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { apiRequest } from "../api";

function Home({ user }) {
    const [posts, setPosts] = useState([]);
    const [title, setTitle] = useState("");
    const [content, setContent] = useState("");
    const [error, setError] = useState("");

    async function loadPosts() {
        try {
            const data = await apiRequest("/api/posts/");
            setPosts(data);
        } catch (err) {
            setError(err.message);
        }
    }

    useEffect(() => {
        loadPosts();
    }, []);

    async function handleCreatePost(e) {
        e.preventDefault();
        setError("");

        try {
            await apiRequest("/api/posts/", {
                method: "POST",
                body: JSON.stringify({ title, content })
            });

            setTitle("");
            setContent("");
            loadPosts();
        } catch (err) {
            setError(err.message);
        }
    }

    return (
        <main className="home-page">
            <section className="hero">
                <p className="eyebrow">A SPACE FOR YOUR THOUGHTS</p>
                <h1>Ideas worth sharing.<br />Stories worth reading.</h1>
                <p>
                    Discover stories, share your experiences,
                    and connect through words.
                </p>
            </section>

            {user && (
                <section className="create-post">
                    <h2>Write a new post</h2>

                    <form onSubmit={handleCreatePost}>
                        <input
                            type="text"
                            placeholder="Give your post a title"
                            value={title}
                            onChange={(e) => setTitle(e.target.value)}
                            required
                        />

                        <textarea
                            placeholder="Share your thoughts..."
                            value={content}
                            onChange={(e) => setContent(e.target.value)}
                            required
                        />

                        <button type="submit">Publish Post</button>
                    </form>
                </section>
            )}

            {error && <p className="error-message">{error}</p>}

            <section className="posts-section">
                <div className="section-heading">
                    <div>
                        <p className="eyebrow">THE COMMUNITY</p>
                        <h2>Latest Stories</h2>
                    </div>
                    <span>{posts.length} posts</span>
                </div>

                {posts.length === 0 ? (
                    <p className="empty-message">
                        No posts yet. Be the first to share a story!
                    </p>
                ) : (
                    <div className="posts-grid">
                        {posts.map((post) => (
                            <article className="post-card" key={post.id}>
                                <p className="post-author">
                                    By {post.username}
                                </p>

                                <h3>{post.title}</h3>

                                <p className="post-preview">
                                    {post.content.length > 160
                                        ? post.content.substring(0, 160) + "..."
                                        : post.content}
                                </p>

                                <Link
                                    to={`/post/${post.id}`}
                                    className="read-more"
                                >
                                    Read More →
                                </Link>
                            </article>
                        ))}
                    </div>
                )}
            </section>
        </main>
    );
}

export default Home;
