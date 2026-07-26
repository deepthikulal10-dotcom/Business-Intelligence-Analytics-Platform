import sqlite3
import hashlib
import os

DATABASE = os.path.join(
    os.path.dirname(__file__),
    "..",
    "database",
    "analytics.db"
)


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def login_user(email, password):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM users
        WHERE email=? AND password=?
        """,
        (
            email,
            hash_password(password)
        )
    )

    user = cursor.fetchone()

    conn.close()

    return user
