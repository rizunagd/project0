from database.database import init_db
from models.user import ROLE_RESIDENT, ROLE_UK_ADMIN, ROLE_RSO_ADMIN
from ui.auth import login, register
from ui.menus import resident_menu, uk_admin_menu, rso_admin_menu
from database.database import init_db, get_connection
from security.password import needs_rehash, hash_password

def migrate_legacy_passwords() -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, login, password_hash FROM user")
    rows = cur.fetchall()
    for row in rows:
        if needs_rehash(row["password_hash"]):
            legacy_password = row["password_hash"]  # 'hash1', 'hash2', ...
            new_hash = hash_password(legacy_password)
            cur.execute("UPDATE user SET password_hash = ? WHERE id = ?",
                        (new_hash, row["id"]))
    conn.commit()
    conn.close()

def main():
    init_db()
    migrate_legacy_passwords()
    print("=== UK_App: учёт коммунальных платежей ===")

    while True:
        print("\n1. Войти")
        print("2. Зарегистрироваться (житель)")
        print("0. Выход")
        choice = input("Выберите действие: ")

        if choice == "1":
            user = login()
            if not user:
                continue
            if user.role == ROLE_RESIDENT:
                resident_menu(user)
            elif user.role == ROLE_UK_ADMIN:
                uk_admin_menu(user)
            elif user.role == ROLE_RSO_ADMIN:
                rso_admin_menu(user)
            else:
                print("Неизвестная роль")
        elif choice == "2":
            register()
        elif choice == "0":
            print("До свидания!")
            break


if __name__ == "__main__":
    main()