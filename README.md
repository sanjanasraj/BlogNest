# BlogNest – Full Stack Blogging Website

BlogNest is a full-stack blogging platform where users can create, read, edit, and delete blog posts. Users can also interact with posts through comments.

## Features

- User registration and login
- Secure password hashing
- Session-based authentication
- Create and publish blog posts
- View all published posts
- Read individual blog posts
- Edit and delete your own posts
- Add, edit, and delete comments
- Responsive user interface

## Technologies Used

**Frontend**
- React.js
- JavaScript
- CSS
- Vite

**Backend**
- Python
- Flask
- Flask-CORS
- Flask-Bcrypt

**Database**
- PostgreSQL

**Tools**
- Visual Studio Code
- Git and GitHub
- Postman / Python Requests

## Project Structure

```text
BlogNest/
├── backend/
│   ├── routes/
│   │   ├── auth_routes.py
│   │   ├── post_routes.py
│   │   └── comment_routes.py
│   ├── app.py
│   ├── config.py
│   ├── init_db.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── styles/
│   │   ├── App.jsx
│   │   └── api.js
│   └── package.json
│
└── .gitignore
```

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/sanjanasraj/BlogNest.git
cd BlogNest
```

### 2. Backend setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your PostgreSQL database credentials and Flask secret key in your local configuration.

Start the backend:

```bash
python app.py
```

### 3. Frontend setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local frontend URL shown in your terminal.

## Project Status

Core frontend and backend features have been implemented and tested locally.

## Author

**Sanjana S Raj**

GitHub: [@sanjanasraj](https://github.com/sanjanasraj)
