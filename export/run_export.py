import os
import sys

# Чтобы скрипт видел папку database и работал при запуске из любого места
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.database import get_connection
from export.exporter import Exporter


def fetch_apartments_with_owner() -> list[dict]:
    conn = get_connection()
    cur = conn.cursor()
    # SQL-запрос с JOIN (Квартира + Владелец)
    cur.execute("""
        SELECT a.id AS apartment_id,
               a.number,
               a.address,
               a.area,
               u.id AS user_id,
               u.full_name,
               u.passport,
               u.role
        FROM apartment a
        LEFT JOIN user u ON u.id = a.user_id
        ORDER BY a.id
    """)
    rows = cur.fetchall()
    conn.close()

    result = []
    for r in rows:
        # Формируем вложенный объект owner (владелец)
        owner = None
        if r["user_id"] is not None:
            owner = {
                "id": r["user_id"],
                "full_name": r["full_name"],
                "passport": r["passport"],
                "role": r["role"]
            }

        # Структура самой квартиры
        result.append({
            "id": r["apartment_id"],
            "number": r["number"],
            "address": r["address"],
            "area": r["area"],
            "owner": owner  # Сюда вкладываем данные о пользователе
        })
    return result


def main():
    print("Извлечение данных из БД...")
    rows = fetch_apartments_with_owner()

    # Базовые колонки для CSV
    columns = ["id", "number", "address", "area"]

    print("Запуск сериализации в JSON, CSV, XML, YAML...")
    exporter = Exporter(rows, columns)
    exporter.export_all("out")


if __name__ == "__main__":
    main()