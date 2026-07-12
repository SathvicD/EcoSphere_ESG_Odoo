import os

class Config:
    # Flask
    SECRET_KEY = os.environ.get("ECOS_SECRET_KEY", "dev-change-me")

    # MySQL
    MYSQL_HOST = os.environ.get("ECOS_MYSQL_HOST", "127.0.0.1")
    MYSQL_PORT = int(os.environ.get("ECOS_MYSQL_PORT", "3306"))
    MYSQL_USER = os.environ.get("ECOS_MYSQL_USER", "root")
    MYSQL_PASSWORD = os.environ.get("ECOS_MYSQL_PASSWORD", "")
    MYSQL_DB = os.environ.get("ECOS_MYSQL_DB", "ecosphere")

    # Sessions
    SESSION_TYPE = os.environ.get("ECOS_SESSION_TYPE", "filesystem")
    SESSION_COOKIE_NAME = os.environ.get("ECOS_SESSION_COOKIE_NAME", "ecos_session")
    SESSION_PERMANENT = False

    # Security
    BCRYPT_ROUNDS = int(os.environ.get("ECOS_BCRYPT_ROUNDS", "12"))

