
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db_connection


class User(UserMixin):
    def __init__(self, user_data):
        self.id = user_data["id"]
        self.full_name = user_data["full_name"]
        self.email = user_data["email"]
        self.role = user_data["role"]
        self.education = user_data["education"]
        self.experience = user_data["experience"]
        self.bio = user_data["bio"]
        self.location = user_data["location"]


def create_user(full_name, email, password, role):
    password_hash = generate_password_hash(password)

    connection = get_db_connection()

    try:
        connection.execute(
            """
            INSERT INTO users (full_name, email, password_hash, role)
            VALUES (?, ?, ?, ?)
            """,
            (full_name, email, password_hash, role)
        )
        connection.commit()
        return True

    except Exception:
        return False

    finally:
        connection.close()


def get_user_by_email(email):
    connection = get_db_connection()

    user_data = connection.execute(
        "SELECT * FROM users WHERE email = ?",
        (email,)
    ).fetchone()

    connection.close()

    if user_data:
        return User(user_data)

    return None


def get_user_by_id(user_id):
    connection = get_db_connection()

    user_data = connection.execute(
        "SELECT * FROM users WHERE id = ?",
        (user_id,)
    ).fetchone()

    connection.close()

    if user_data:
        return User(user_data)

    return None


def verify_password(user, password):
    connection = get_db_connection()

    user_data = connection.execute(
        "SELECT password_hash FROM users WHERE id = ?",
        (user.id,)
    ).fetchone()

    connection.close()

    if user_data:
        return check_password_hash(user_data["password_hash"], password)

    return False
