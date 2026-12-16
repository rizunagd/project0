"""Генератор PBKDF2-хешей для database/seed.sql.

Запуск из корня проекта:
    python generate_hashes.py

Вывод копируется в seed.sql вместо старых заглушек "hash1", "hash2", ...
"""

from security.password import hash_password

# Логин -> пароль в открытом виде (только для генерации seed!)
USERS = [
    ("ivanov",    "ivanov123"),
    ("petrov",    "petrov123"),
    ("sidorova",  "sidorova123"),
    ("admin_uk",  "admin_uk123"),
    ("admin_rso", "admin_rso123"),
]


def main() -> None:
    print("-- Сгенерированные хеши (вставить в database/seed.sql):\n")
    for login, password in USERS:
        print(f"-- {login} / {password}")
        print(hash_password(password))
        print()


if __name__ == "__main__":
    main()