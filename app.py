from flask import Flask, jsonify, request, session, redirect, url_for


from config import Config
from db import get_conn
from auth import (
    validate_signup_payload,
    validate_signin_payload,
    hash_password,
    verify_password,
)

app = Flask(__name__, static_folder=".")
app.config.from_object(Config)
Session(app)


def get_user_by_email(conn, email: str):
    cur = conn.cursor(dictionary=True)
    cur.execute(
        "SELECT id, name, email, phone, password_hash FROM users WHERE email = %s",
        (email,),
    )
    row = cur.fetchone()
    cur.close()
    return row



@app.post("/signup")
def signup():
    payload = request.get_json(silent=True) or {}
    errors = validate_signup_payload(payload)
    if errors:
        return jsonify({"ok": False, "errors": errors}), 400

    name = payload["name"].strip()
    email = payload["email"].strip().lower()
    phone = payload["phone"].strip()
    password = payload["password"]

    try:
        conn = get_conn()
        # Ensure email unique at application level + return nice error
        existing = get_user_by_email(conn, email)
        if existing:
            conn.close()
            return jsonify({"ok": False, "errors": {"email": "Email already exists."}}), 409

        password_hash = hash_password(password)

        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO users (name, email, phone, password_hash, created_at)
            VALUES (%s, %s, %s, %s, NOW())
            """,
            (name, email, phone, password_hash),
        )
        conn.commit()
        cur.close()
        conn.close()

        return jsonify({"ok": True, "message": "Account created successfully."}), 201
    except Exception as e:
        # Avoid leaking internals
        return jsonify({"ok": False, "message": "Signup failed. Please try again."}), 500


@app.post("/signin")
def signin():
    payload = request.get_json(silent=True) or {}
    errors = validate_signin_payload(payload)
    if errors:
        return jsonify({"ok": False, "errors": errors}), 400

    email = payload["email"].strip().lower()
    password = payload["password"]

    try:
        conn = get_conn()
        user = get_user_by_email(conn, email)
        conn.close()

        if not user:
            return jsonify({"ok": False, "message": "Invalid credentials."}), 401

        stored_hash = user["password_hash"]
        # MySQL connector might return bytes; ensure correct type
        if isinstance(stored_hash, str):
            stored_hash = stored_hash.encode("utf-8")

        if not verify_password(password, stored_hash):
            return jsonify({"ok": False, "message": "Invalid credentials."}), 401

        session["user_id"] = user["id"]
        session["user_name"] = user["name"]

        return jsonify({"ok": True, "message": "Signed in successfully."}), 200
    except Exception:
        return jsonify({"ok": False, "message": "Signin failed. Please try again."}), 500


@app.get("/me")
def me():
    if "user_id" not in session:
        return jsonify({"ok": False, "message": "Not authenticated."}), 401
    return jsonify({"ok": True, "name": session.get("user_name")}), 200


@app.post("/logout")
def logout():
    session.clear()
    return jsonify({"ok": True, "message": "Logged out."}), 200


if __name__ == "__main__":
    # Development only
    app.run(host="127.0.0.1", port=5000, debug=True)

