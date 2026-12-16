from database.database import get_connection
from security.password import hash_password, needs_rehash


def migrate():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, login, password_hash FROM user")
    rows = cur.fetchall()

    updated = 0
    for row in rows:
        if needs_rehash(row["password_hash"]):
            # Старый пароль — сама строка-заглушка ("hash1", "hash2", ...)
            legacy = row["password_hash"]
            new_hash = hash_password(legacy)
            cur.execute("UPDATE user SET password_hash = ? WHERE id = ?",
                        (new_hash, row["id"]))
            updated += 1

    conn.commit()
    conn.close()
    print(f"Перехешировано: {updated} из {len(rows)}")


if __name__ == "__main__":
    migrate()