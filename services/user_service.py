from models.user import User, ROLE_RESIDENT, ROLE_NAMES
from repositories import user_repository, apartment_repository
from security.password import hash_password

def get_all() -> list[User]:
    return user_repository.get_all()


def register_resident(full_name: str, passport: str, address: str,
                      login: str, password: str) -> None:
    if not full_name.strip():
        raise Exception("ФИО не может быть пустым")
    if not passport.strip():
        raise Exception("Серия и номер паспорта не могут быть пустыми")
    if not address.strip():
        raise Exception("Адрес не может быть пустым")
    if not login.strip() or not password.strip():
        raise Exception("Логин и пароль не могут быть пустыми")
    if len(password) < 6:
        raise Exception("Пароль должен содержать минимум 6 символов")

    for u in user_repository.get_all():
        if u.login.lower() == login.lower():
            raise Exception("Пользователь с таким логином уже существует")
        if u.passport == passport.strip():
            raise Exception("Пользователь с таким паспортом уже существует")

    user_repository.create(full_name.strip(), passport.strip(), address.strip(),
                           login.strip(), hash_password(password), ROLE_RESIDENT)


def create_user(full_name: str, passport: str, address: str,
                login: str, password: str, role: str) -> None:
    if role not in ROLE_NAMES:
        raise Exception("Недопустимая роль")
    if not full_name.strip():
        raise Exception("ФИО не может быть пустым")
    if not password or len(password) < 6:
        raise Exception("Пароль должен содержать минимум 6 символов")

    for u in user_repository.get_all():
        if u.login.lower() == login.lower():
            raise Exception("Пользователь с таким логином уже существует")
        if u.passport == passport.strip():
            raise Exception("Пользователь с таким паспортом уже существует")

    user_repository.create(full_name.strip(), passport.strip(), address.strip(),
                           login.strip(), hash_password(password), role)


def delete_user(user_id: int) -> None:
    apt = apartment_repository.get_by_user_id(user_id)
    if apt:
        raise Exception(f"Нельзя удалить: за пользователем закреплена квартира {apt.number}")
    user_repository.delete(user_id)