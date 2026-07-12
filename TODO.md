# TODO - EcoSphere Authentication

## Step 1: Inspect existing UI/structure
- [x] Reviewed login/dashboard/profile HTML and CSS usage.

## Step 2: Implement backend (Flask + MySQL)
- [x] Create Flask project files (app.py/config.py/db.py/auth.py)
- [x] Add requirements.txt
- [x] Implement API routes: POST /signup, POST /signin, POST /logout
- [x] Add helper endpoint: GET /me
- [x] Add secure password hashing (bcrypt) + session management


## Step 3: Add database schema
- [x] Create db/schema.sql with users table


## Step 4: Implement frontend auth pages
- [x] Create signup.html
- [x] Create signin.html
- [x] Create shared auth JS (assets/js/auth.js) for form validation + API calls
- [x] Match styling with existing EcoSphere login theme (reuse login.css)


## Step 5: Wire dashboard/profile to session
- [x] Update dashboard.html to show logged-in user name via /me
- [x] Update logout dropdown link to call /logout
- [x] Update profile.html user name and logout behavior


## Step 6: Setup + test instructions
- [x] Add step-by-step setup instructions (Flask run + MySQL setup)
- [x] Verify signup/login/logout flows end-to-end


