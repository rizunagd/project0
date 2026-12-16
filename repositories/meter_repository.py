from database.database import get_connection
from models.meter import Meter


def _map(row) -> Meter:
    return Meter(*row)


def get_all() -> list[Meter]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, serial_number, type, unit, apartment_id FROM meter ORDER BY id")
    rows = cur.fetchall()
    conn.close()
    return [_map(r) for r in rows]


def get_by_id(meter_id: int) -> Meter | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, serial_number, type, unit, apartment_id FROM meter WHERE id = ?",
                (meter_id,))
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None


def get_by_apartment(apartment_id: int) -> list[Meter]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, serial_number, type, unit, apartment_id FROM meter "
                "WHERE apartment_id = ? ORDER BY id", (apartment_id,))
    rows = cur.fetchall()
    conn.close()
    return [_map(r) for r in rows]


def create(serial_number: str, type_: str, unit: str, apartment_id: int) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO meter(serial_number, type, unit, apartment_id) VALUES (?, ?, ?, ?)",
                (serial_number, type_, unit, apartment_id))
    conn.commit()
    conn.close()


def update(meter_id: int, serial_number: str, type_: str, unit: str, apartment_id: int) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE meter SET serial_number = ?, type = ?, unit = ?, apartment_id = ? "
                "WHERE id = ?", (serial_number, type_, unit, apartment_id, meter_id))
    conn.commit()
    conn.close()


def delete(meter_id: int) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM meter WHERE id = ?", (meter_id,))
    conn.commit()
    conn.close()