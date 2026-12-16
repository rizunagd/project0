from database.database import get_connection
from models.apartment import Apartment


def _map(row) -> Apartment:
    return Apartment(*row)


def get_all() -> list[Apartment]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, number, address, area, user_id FROM apartment ORDER BY id")
    rows = cur.fetchall()
    conn.close()
    return [_map(r) for r in rows]


def get_by_id(apartment_id: int) -> Apartment | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, number, address, area, user_id FROM apartment WHERE id = ?",
                (apartment_id,))
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None


def get_by_user_id(user_id: int) -> Apartment | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, number, address, area, user_id FROM apartment WHERE user_id = ?",
                (user_id,))
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None


def create(number: str, address: str, area: float | None, user_id: int | None = None) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO apartment(number, address, area, user_id) VALUES (?, ?, ?, ?)",
                (number, address, area, user_id))
    conn.commit()
    conn.close()


def update(apartment_id: int, number: str, address: str,
           area: float | None, user_id: int | None) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE apartment SET number = ?, address = ?, area = ?, user_id = ? "
                "WHERE id = ?", (number, address, area, user_id, apartment_id))
    conn.commit()
    conn.close()


def delete(apartment_id: int) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM apartment WHERE id = ?", (apartment_id,))
    conn.commit()
    conn.close()