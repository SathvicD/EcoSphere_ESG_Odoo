import re
import bcrypt

from config import Config

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


def validate_signup_payload(payload: dict):
    errors = {}

    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip().lower()
    phone = (payload.get("phone") or "").strip()
    password = payload.get("password") or ""
    confirm = payload.get("confirmPassword") or ""

    if not name:
        errors["name"] = "Full name is required."
    elif len(name) < 2:
        errors["name"] = "Full name is too short."

    if not email:
        errors["email"] = "Email is required."
    elif not EMAIL_RE.match(email):
        errors["email"] = "Enter a valid email address."

    # Simple phone validation: digits + common separators
    if not phone:
        errors["phone"] = "Phone number is required."
    elif not re.fullmatch(r"[0-9+()\-\s]{7,20}", phone):
        errors["phone"] = "Enter a valid phone number."

    if not password:
        errors["password"] = "Password is required."
    elif len(password) < 8:
        errors["password"] = "Password must be at least 8 characters."

    if confirm != password:
        errors["confirmPassword"] = "Passwords do not match."

    return errors


def validate_signin_payload(payload: dict):
    errors = {}

    email = (payload.get("email") or "").strip().lower()
    password = payload.get("password") or ""

    if not email:
        errors["email"] = "Email is required."
    elif not EMAIL_RE.match(email):
        errors["email"] = "Enter a valid email address."

    if not password:
        errors["password"] = "Password is required."

    return errors


def hash_password(plain_password: str) -> bytes:
    salt = bcrypt.gensalt(rounds=Config.BCRYPT_ROUNDS)
    return bcrypt.hashpw(plain_password.encode("utf-8"), salt)


def verify_password(plain_password: str, password_hash: bytes) -> bool:
    return bcrypt.checkpw(plain_password.encode("utf-8"), password_hash)

