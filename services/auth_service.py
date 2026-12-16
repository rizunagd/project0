from repositories import user_repository
from models.user import User
from security.password import verify_password, needs_rehash, hash_password


def authenticate(login: str, password: str) -> User | None:
    user = user_repository.get_by_login(login)
    if not user:
        return None

    if not verify_password(password, user.password_hash):
        return None

    # Прозрачная миграция устаревших хешей (заглушки или старые итерации)
    if needs_rehash(user.password_hash):
        new_hash = hash_password(password)
        user_repository.update_password_hash(user.id, new_hash)

    return user