# ESG Gamification Platform — Backend

FastAPI + MySQL backend for the hackathon project. Built for a 3-person team:
- **Frontend teammate** → consumes the REST API below (React)
- **Database teammate** → just needs to create an empty MySQL database; tables are auto-created by SQLAlchemy on startup
- **You (backend)** → owns everything in `app/`

## Folder Structure

```
backend/
│
├── app/
│   ├── main.py          # FastAPI app, includes all routers, CORS, table creation
│   ├── database.py      # MySQL engine/session (only DB connection lives here)
│   ├── models.py        # ALL SQLAlchemy models (Employee, Department, Challenge, etc.)
│   ├── auth.py          # Register / Login / JWT
│   ├── environment.py   # Carbon transactions, emission factors, ESG goals
│   ├── social.py        # CSR activities, employee participation
│   ├── governance.py    # Policies, compliance issues
│   ├── challenge.py     # Challenges, XP, rewards, badges
│   ├── dashboard.py     # Overall ESG score, leaderboard, dashboard summary
│   └── utils.py         # Helper functions (dates, score/XP math)
│
├── .env
├── requirements.txt
└── README.md
```

## API Flow

```
React
   │
   ▼
<domain>.py  (e.g. environment.py)
   │
   ▼
database.py
   │
   ▼
MySQL
```

No repository/service layers — routes query the DB directly via SQLAlchemy, e.g.:

```python
@router.get("/api/challenges")
def get_challenges(db: Session = Depends(get_db)):
    return db.query(Challenge).all()
```

## Setup

1. **Create the MySQL database** (your DB teammate just needs to run this once):
   ```sql
   CREATE DATABASE esg_platform;
   ```

2. **Install dependencies**:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure `.env`** — update `DATABASE_URL` with your actual MySQL user/password:
   ```
   DATABASE_URL=mysql+pymysql://root:yourpassword@localhost:3306/esg_platform
   JWT_SECRET_KEY=some-random-string
   ```

4. **Run the server**:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

5. **Open Swagger docs** to test every endpoint interactively:
   ```
   http://localhost:8000/docs
   ```

   All tables are created automatically on first run — no manual migrations needed.

## Auth

Most write endpoints (and any endpoint using `current_user`) require a Bearer token.

1. `POST /api/auth/register` → create an account
2. `POST /api/auth/login` → returns `{ "access_token": "...", "token_type": "bearer" }`
3. Send subsequent requests with header: `Authorization: Bearer <access_token>`

In Swagger UI, use the **Authorize** button (works with `/api/auth/login-form`).

## Endpoint Reference

### Auth (`/api/auth`)
| Method | Path | Description |
|---|---|---|
| POST | `/register` | Create employee account |
| POST | `/login` | Login (JSON body), returns JWT |
| POST | `/login-form` | Login (OAuth2 form, for Swagger Authorize button) |
| GET | `/me` | Get current logged-in user |

### Environment (`/api/environment`)
| Method | Path | Description |
|---|---|---|
| POST | `/emission-factors` | Add an emission factor (kg CO2/unit) |
| GET | `/emission-factors` | List emission factors |
| POST | `/transactions` | Log a carbon transaction (auth required) |
| GET | `/transactions` | List all transactions (optionally by employee_id) |
| GET | `/transactions/me` | My transactions (auth required) |
| DELETE | `/transactions/{id}` | Delete a transaction |
| GET | `/total-emissions` | Org-wide total CO2 emitted |
| POST | `/goals` | Create ESG goal |
| GET | `/goals` | List ESG goals |
| PATCH | `/goals/{id}` | Update goal progress/status |
| DELETE | `/goals/{id}` | Delete goal |

### Social (`/api/social`)
| Method | Path | Description |
|---|---|---|
| POST | `/activities` | Create CSR activity (auth required) |
| GET | `/activities` | List CSR activities (optional `status` filter) |
| GET | `/activities/{id}` | Get one activity |
| DELETE | `/activities/{id}` | Delete activity |
| POST | `/activities/{id}/join` | Join an activity (auth required) |
| GET | `/activities/{id}/participants` | List participants |
| GET | `/participation/me` | My participation history (auth required) |
| GET | `/total-volunteer-hours` | Org-wide total volunteer hours |

### Governance (`/api/governance`)
| Method | Path | Description |
|---|---|---|
| POST | `/policies` | Create policy (auth required) |
| GET | `/policies` | List policies (optional `category` filter) |
| DELETE | `/policies/{id}` | Delete policy |
| POST | `/compliance-issues` | Report a compliance issue (auth required) |
| GET | `/compliance-issues` | List issues (filter by `status`/`severity`) |
| PATCH | `/compliance-issues/{id}` | Update status/assignee/severity |
| DELETE | `/compliance-issues/{id}` | Delete issue |

### Challenges (`/api/challenges`)
| Method | Path | Description |
|---|---|---|
| POST | `/` | Create a challenge |
| GET | `/` | List challenges (optional `status` filter) |
| DELETE | `/{id}` | Delete challenge |
| POST | `/{id}/join` | Join a challenge (auth required) |
| POST | `/{id}/complete` | Complete challenge → awards XP + auto-checks badges (auth required) |
| GET | `/my-progress` | My challenge participation (auth required) |
| POST | `/badges` | Create a badge |
| GET | `/badges` | List all badges |
| GET | `/badges/me` | My earned badges (auth required) |
| POST | `/rewards` | Create a reward |
| GET | `/rewards` | List active rewards |
| POST | `/rewards/{id}/redeem` | Redeem a reward with XP (auth required) |
| GET | `/rewards/redemptions/me` | My redemption history (auth required) |

### Dashboard (`/api/dashboard`)
| Method | Path | Description |
|---|---|---|
| GET | `/leaderboard` | Top employees by XP (`?limit=10`) |
| GET | `/esg-score` | Environment / Social / Governance / Overall scores |
| GET | `/summary` | Full dashboard summary (scores + all key metrics) |

## Notes for the team

- **XP & Levels**: every 100 XP = 1 level (see `utils.calculate_level`). Tune this in `utils.py` if needed.
- **ESG Score formula**: currently a simple weighted average (34/33/33) computed live in `dashboard.py` — easy to tweak for the demo.
- **Badges** are auto-awarded when an employee's `total_xp` crosses a badge's `xp_threshold`, checked right after completing a challenge.
- If you add a new domain area, follow the existing pattern: new file in `app/`, define Pydantic schemas + routes, then `include_router()` it in `main.py`.
