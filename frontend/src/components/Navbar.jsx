
import { Link } from "react-router-dom";

function Navbar({ user, onLogout }) {
    return (
        <nav className="navbar">
            <Link to="/" className="logo">
                BlogNest<span>.</span>
            </Link>

            <div className="nav-links">
                <Link to="/">Home</Link>

                {user ? (
                    <>
                        <span className="nav-user">
                            Hi, {user.username}
                        </span>

                        <button onClick={onLogout} className="logout-btn">
                            Logout
                        </button>
                    </>
                ) : (
                    <>
                        <Link to="/login">Login</Link>
                        <Link to="/register" className="nav-register">
                            Get Started
                        </Link>
                    </>
                )}
            </div>
        </nav>
    );
}

export default Navbar;
