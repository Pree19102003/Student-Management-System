# Student Management System - Frontend Client

This is the frontend client for the **Student Management System** teaching project. It is built strictly with **HTML5, CSS3, and Vanilla JavaScript (Fetch API)** to demonstrate core web fundamentals without the complexity of frontend frameworks or build tools.

---

## 🏛️ Architecture & File Structure

```
frontend/
├── index.html         # Main institutional dashboard (Metrics, stats bars, recent activity)
├── students.html      # Student management directory (Search, filter, modals, CRUD operations)
├── netlify.toml       # Netlify static hosting deployment settings
├── css/
│   └── style.css      # Custom responsive CSS design system
└── js/
    ├── config.js      # Centralized API base URL config (Local vs Render)
    ├── api.js         # Modular Fetch API service (GET, POST, PUT, DELETE, Health, Stats)
    ├── dashboard.js   # Dashboard metrics and health check controller
    └── students.js    # Students directory CRUD controller and modal manager
```

---

## 💻 Running the Frontend Locally

### Option 1: Using VS Code "Live Server" Extension (Recommended)
1. Open the project folder in VS Code.
2. Install the **Live Server** extension (by Ritwick Dey).
3. Right-click on `frontend/index.html` and choose **"Open with Live Server"**.
4. The frontend will launch at `http://127.0.0.1:5500/frontend/index.html`.

### Option 2: Using Python's Built-in HTTP Server
In your terminal, navigate to the `frontend` folder and run:
```powershell
cd frontend
python -m http.server 5500
```
Open your browser to `http://127.0.0.1:5500/`.

---

## 🌐 Connecting to the Backend

The frontend automatically detects whether you are running locally:
- When opened on `localhost` or `127.0.0.1` (or directly via `file://`), it connects to `http://127.0.0.1:8000/api`.
- When deployed on **Netlify**, open `js/config.js` and set:
  ```javascript
  PRODUCTION_API_URL: "https://your-backend-app.onrender.com/api",
  ```
