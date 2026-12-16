from database.database import get_connection
from models.invoice import Invoice


def _map(row) -> Invoice:
    return Invoice(*row)


def get_all() -> list[Invoice]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT i.id, i.apartment_id, i.period, i.amount, i.status, a.number
        FROM invoice i
        JOIN apartment a ON a.id = i.apartment_id
        ORDER BY i.period DESC, i.id DESC
    """)
    rows = cur.fetchall()
    conn.close()
    return [_map(r) for r in rows]


def get_by_id(invoice_id: int) -> Invoice | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, apartment_id, period, amount, status FROM invoice WHERE id = ?",
                (invoice_id,))
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None


def get_by_apartment(apartment_id: int) -> list[Invoice]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT i.id, i.apartment_id, i.period, i.amount, i.status, a.number
        FROM invoice i
        JOIN apartment a ON a.id = i.apartment_id
        WHERE i.apartment_id = ?
        ORDER BY i.period DESC
    """, (apartment_id,))
    rows = cur.fetchall()
    conn.close()
    return [_map(r) for r in rows]


def create(apartment_id: int, period: str, amount: float, status: str = "unpaid") -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO invoice(apartment_id, period, amount, status) VALUES (?, ?, ?, ?)",
                (apartment_id, period, amount, status))
    conn.commit()
    conn.close()


def update(invoice_id: int, apartment_id: int, period: str,
           amount: float, status: str) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE invoice SET apartment_id = ?, period = ?, amount = ?, status = ? "
                "WHERE id = ?", (apartment_id, period, amount, status, invoice_id))
    conn.commit()
    conn.close()


def set_status(invoice_id: int, status: str) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE invoice SET status = ? WHERE id = ?", (status, invoice_id))
    conn.commit()
    conn.close()


def delete(invoice_id: int) -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM invoice WHERE id = ?", (invoice_id,))
    conn.commit()
    conn.close()