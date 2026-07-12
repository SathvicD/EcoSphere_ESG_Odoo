# EcoSphere Project

This repository contains a complete ESG platform with two main parts:

- `backend/` - FastAPI backend with SQLite database and REST API endpoints.
- `EcoSphere/` - Static dark-themed HTML frontend pages for the ESG app.

## backend

The backend lives in `backend/app/` and includes:

- `database.py` - SQLAlchemy SQLite connection setup.
- `models.py` - ORM models for departments, emissions, CSR, governance, gamification, and notifications.
- `main.py` - FastAPI app with seeded data and API endpoints.
- `database.db` - SQLite file created and seeded automatically when the backend runs.

### Run backend

```powershell
cd backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Then access the API at `http://127.0.0.1:8000/api/overview`.

## EcoSphere React frontend

The `frontend/` folder now contains the EcoSphere React app.
It uses React Router for page navigation and fetches ESG data from the backend API.

### Run EcoSphere React frontend

```powershell
cd frontend
npm install
npm run dev -- --host 127.0.0.1 --port 3000
```

Then open `http://127.0.0.1:3000/` in the browser.

## Database

The SQLite database is stored at `backend/database.db`.
It is created and seeded automatically by the backend when it starts.

## Verified status

- Backend API is running and responding on `127.0.0.1:8000`.
- Static `EcoSphere/` pages are available as the primary frontend.
