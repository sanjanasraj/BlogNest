
import { useEffect, useState } from "react";
import {
    BrowserRouter,
    Routes,
    Route
} from "react-router-dom";

import Navbar from "./components/Navbar";
import Register from "./pages/Register";
import Login from "./pages/Login";
import Home from "./pages/Home";
import PostDetails from "./pages/PostDetails";

import { apiRequest } from "./api";
import "./styles/style.css";

function AppContent() {
    const [user, setUser] = useState(null);

    useEffect(() => {
        async function checkUser() {
            try {
                const data = await apiRequest("/api/auth/me");
                setUser(data);
            } catch {
                setUser(null);
            }
        }

        checkUser();
    }, []);

    async function handleLogout() {
        try {
            await apiRequest("/api/auth/logout", {
                method: "POST"
            });

            setUser(null);
        } catch (error) {
            console.error("Logout failed:", error);
        }
    }

    return (
        <>
            <Navbar user={user} onLogout={handleLogout} />

            <Routes>
                <Route path="/" element={<Home user={user} />} />
                <Route
                    path="/login"
                    element={<Login onLogin={setUser} />}
                />
                <Route path="/register" element={<Register />} />
                <Route
                    path="/post/:postId"
                    element={<PostDetails user={user} />}
                />
            </Routes>
        </>
    );
}

function App() {
    return (
        <BrowserRouter>
            <AppContent />
        </BrowserRouter>
    );
}

export default App;
