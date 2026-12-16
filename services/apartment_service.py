from models.apartment import Apartment
from repositories import apartment_repository, user_repository


def get_all() -> list[Apartment]:
    return apartment_repository.get_all()


def get_by_user_id(user_id: int) -> Apartment | None:
    return apartment_repository.get_by_user_id(user_id)


def create_apartment(number: str, address: str, area: float | None,
                     user_id: int | None) -> None:
    if not number.strip() or not address.strip():
        raise Exception("Номер лицевого счёта и адрес обязательны")
    for a in apartment_repository.get_all():
        if a.number.lower() == number.lower():
            raise Exception("Квартира с таким лицевым счётом уже существует")
    if user_id is not None:
        if not user_repository.get_by_id(user_id):
            raise Exception("Пользователь не найден")
        if apartment_repository.get_by_user_id(user_id):
            raise Exception("За этим пользователем уже закреплена квартира")
    apartment_repository.create(number.strip(), address.strip(), area, user_id)


def delete_apartment(apartment_id: int) -> None:
    apartment_repository.delete(apartment_id)