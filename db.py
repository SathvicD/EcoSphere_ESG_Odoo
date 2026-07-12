import mysql.connector
from mysql.connector import pooling

from config import Config

_pool = None


def get_pool():
    global _pool
    if _pool is not None:
        return _pool

    _pool = pooling.MySQLConnectionPool(
        pool_name="ecos_pool",
        pool_size=5,
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DB,
    )
    return _pool


def get_conn():
    return get_pool().get_connection()

