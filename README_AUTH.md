# EcoSphere Authentication (Flask + MySQL + Bootstrap)

## What’s included
- `signup.html` / `signin.html` UI (responsive, matches existing EcoSphere login theme)
- Flask backend with APIs:
  - `POST /signup`
  - `POST /signin`
  - `POST /logout`
- Session-based auth + helper:
  - `GET /me` (used to display the logged-in user name on dashboard/profile)
- MySQL schema for `users` table

---

## Folder structure (new/added)
- `app.py`
- `config.py`
- `db.py`
- `auth.py`
- `requirements.txt`
- `db/schema.sql`
- `signup.html`
- `signin.html`
- `assets/js/auth.js`
- `assets/css/auth.css`
- `assets/js/profile-auth.js`

---

## 1) Database setup (MySQL)
1. Create database + table:
   - Open MySQL client and run:
     ```sql
     SOURCE db/schema.sql;
     ```
   - Or copy/paste the contents of `db/schema.sql` into your MySQL tool.

2. Ensure your MySQL user has permissions to read/write the `ecosphere` database.

---

## 2) Backend setup (Flask)
### Windows steps
1. Install Python dependencies (from project root: `Ecosphere`):
   ```bat
   pip install -r requirements.txt
   ```

2. Configure environment variables (recommended):
   - Create system/user environment variables or set them in your terminal before running.

   Required:
   - `ECOS_SECRET_KEY`
   - `ECOS_MYSQL_HOST`
   - `ECOS_MYSQL_PORT`
   - `ECOS_MYSQL_USER`
   - `ECOS_MYSQL_PASSWORD`
   - `ECOS_MYSQL_DB` (defaults to `ecosphere`)

   Example (cmd):
   ```bat
   set ECOS_SECRET_KEY=change-me
   set ECOS_MYSQL_HOST=127.0.0.1
   set ECOS_MYSQL_PORT=3306
   set ECOS_MYSQL_USER=root
   set ECOS_MYSQL_PASSWORD=yourpassword
   set ECOS_MYSQL_DB=ecosphere
   ```

3. Start the server:
   ```bat
   python app.py
   ```

   Server runs at: `http://127.0.0.1:5000`

---

## 3) Frontend setup
### Important (sessions)
- Your browser must send cookies to Flask.
- Best practice: open the HTML via the Flask server or serve static files from the same origin.

#### Option A (simple): Serve pages from Flask
Since `app.py` uses Flask with static files from the repo root, you can open URLs like:
- `http://127.0.0.1:5000/signin.html`
- `http://127.0.0.1:5000/signup.html`
- `http://127.0.0.1:5000/dashboard.html`

#### Option B: If you open from file://
It may fail because cookies/sessions won’t work reliably across origins.

---

## 4) Test the flow
1. Go to `/signup.html` and create a user.
2. Go to `/signin.html` and sign in.
3. You’ll be redirected to `dashboard.html`.
4. Your name is fetched from `GET /me` and displayed in the dropdown.
5. Click **Sign out** to call `/logout` and return to `signin.html`.

---

## API behavior (quick reference)
### POST /signup
Request JSON:
```json
{
  "name": "Jane Doe",
  "email": "jane@company.com",
  "phone": "+1 (555) 013-2048",
  "password": "password123",
  "confirmPassword": "password123"
}
```
Responses:
- `201` on success
- `400` on validation errors
- `409` if email already exists

### POST /signin
Request JSON:
```json
{ "email": "jane@company.com", "password": "password123" }
```
Responses:
- `200` on success (session created)
- `400` on validation errors
- `401` for invalid credentials

### POST /logout
- Clears session; returns `200`.

### GET /me
- Returns `{ "ok": true, "name": "..." }` if authenticated.
- Returns `401` if not authenticated.

---

## Notes / Security
- Passwords are hashed using `bcrypt` (no plaintext storage).
- Queries use parameterized SQL to prevent SQL injection.
- Session cookie is managed via `Flask-Session`.

