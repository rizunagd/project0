import hashlib
import hmac
import os
import secrets

# Формат хранения: pbkdf2_sha256$<iterations>$<salt_hex>$<hash_hex>
ALGORITHM = "pbkdf2_sha256"
ITERATIONS = 200_000
SALT_BYTES = 16


def hash_password(password: str, *, iterations: int = ITERATIONS) -> str:
    """Возвращает строку вида: pbkdf2_sha256$200000$<salt>$<hash>."""
    if not isinstance(password, str) or not password:
        raise ValueError("Пароль не может быть пустым")

    salt = secrets.token_bytes(SALT_BYTES)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        iterations,
    )
    return f"{ALGORITHM}${iterations}${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    """Проверяет пароль против сохранённого хеша. Безопасно к мусору в БД."""
    if not password or not stored:
        return False

    # Совместимость со старыми заглушками из seed.sql ("hash1", "hash2", ...)
    if not stored.startswith(f"{ALGORITHM}$"):
        # старый формат: "hash<id>" — принимаем как пароль
        return hmac.compare_digest(password, stored)

    try:
        algorithm, iterations_str, salt_hex, hash_hex = stored.split("$", 3)
        if algorithm != ALGORITHM:
            return False
        iterations = int(iterations_str)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(hash_hex)
    except (ValueError, TypeError):
        return False

    actual = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        iterations,
    )
    return hmac.compare_digest(actual, expected)


def needs_rehash(stored: str) -> bool:
    """True, если хеш устарел (заглушка или меньше итераций, чем сейчас)."""
    if not stored or not stored.startswith(f"{ALGORITHM}$"):
        return True
    try:
        _, iterations_str, _, _ = stored.split("$", 3)
        return int(iterations_str) < ITERATIONS
    except (ValueError, TypeError):
        return True