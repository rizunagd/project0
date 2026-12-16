from models.user import User
from services import auth_service, user_service


def login() -> User | None:
    print("\n===== Авторизация =====")
    login_value = input("Логин: ")
    password_value = input("Пароль: ")
    user = auth_service.authenticate(login_value, password_value)
    if not user:
        print("Неверный логин или пароль")
        return None
    print(f"Добро пожаловать, {user.full_name} ({user.role_name})")
    return user


def register() -> None:
    print("\n===== Регистрация жителя =====")
    full_name = input("ФИО: ")
    passport = input("Паспорт (серия и номер): ")
    address = input("Адрес: ")
    login_value = input("Логин: ")
    password_value = input("Пароль (мин. 6 символов): ")
    try:
        user_service.register_resident(full_name, passport, address,
                                       login_value, password_value)
        print("Регистрация успешна. Теперь вы можете войти.")
    except Exception as e:
        print(f"Ошибка: {e}")