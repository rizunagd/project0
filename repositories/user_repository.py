from database.database import get_connection
from models.user import User


def _map(row) -> User:
    return User(*row)


def get_all() -> list[User]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, full_name, passport, address, login, password_hash, role "
        "FROM user ORDER BY id"
    )
    rows = cur.fetchall()
    conn.close()
    return [_map(r) for r in rows]


def get_by_id(user_id: int) -> User | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, full_name, passport, address, login, password_hash, role "
        "FROM user WHERE id = ?",
        (user_id,),
    )
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None


def get_by_login(login: str) -> User | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, full_name, passport, address, login, password_hash, role "
        "FROM user WHERE login = ?",
        (login,),
    )
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None


def create(full_name: str, passport: str, address: str,
           login: str, password_hash: str, role: str) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO user(full_name, passport, address, login, password_hash, role) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (full_name, passport, address, login, password_hash, role),
    )
    conn.commit()
    conn.close()


def update(user_id: int, full_name: str, passport: str,
           address: str, login: str, role: str) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE user SET full_name = ?, passport = ?, address = ?, login = ?, role = ? "
        "WHERE id = ?",
        (full_name, passport, address, login, role, user_id),
    )
    conn.commit()
    conn.close()


def update_password_hash(user_id: int, password_hash: str) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE user SET password_hash = ? WHERE id = ?",
                (password_hash, user_id))
    conn.commit()
    conn.close()


def delete(user_id: int) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM user WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()