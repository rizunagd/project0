from database.database import get_connection
from models.reading import Reading


def _map(row) -> Reading:
    return Reading(*row)


def get_all() -> list[Reading]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT r.id, r.meter_id, r.value, r.period, m.type, m.serial_number
        FROM reading r
        JOIN meter m ON m.id = r.meter_id
        ORDER BY r.period DESC, r.id DESC
    """)
    rows = cur.fetchall()
    conn.close()
    return [_map(r) for r in rows]


def get_by_id(reading_id: int) -> Reading | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, meter_id, value, period FROM reading WHERE id = ?", (reading_id,))
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None


def get_by_apartment(apartment_id: int) -> list[Reading]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT r.id, r.meter_id, r.value, r.period, m.type, m.serial_number
        FROM reading r
        JOIN meter m ON m.id = r.meter_id
        WHERE m.apartment_id = ?
        ORDER BY r.period DESC, r.id DESC
    """, (apartment_id,))
    rows = cur.fetchall()
    conn.close()
    return [_map(r) for r in rows]


def get_by_meter_and_period(meter_id: int, period: str) -> Reading | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, meter_id, value, period FROM reading "
                "WHERE meter_id = ? AND period = ?", (meter_id, period))
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None


def create(meter_id: int, value: float, period: str) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO reading(meter_id, value, period) VALUES (?, ?, ?)",
                (meter_id, value, period))
    conn.commit()
    conn.close()


def update(reading_id: int, value: float, period: str) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE reading SET value = ?, period = ? WHERE id = ?",
                (value, period, reading_id))
    conn.commit()
    conn.close()


def delete(reading_id: int) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM reading WHERE id = ?", (reading_id,))
    conn.commit()
    conn.close()