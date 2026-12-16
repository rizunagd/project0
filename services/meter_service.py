from models.meter import Meter
from repositories import meter_repository, apartment_repository


def get_by_apartment(apartment_id: int) -> list[Meter]:
    return meter_repository.get_by_apartment(apartment_id)


def create_meter(serial_number: str, type_: str, unit: str, apartment_id: int) -> None:
    if not serial_number.strip() or not type_.strip() or not unit.strip():
        raise Exception("Все поля счётчика обязательны")
    if not apartment_repository.get_by_id(apartment_id):
        raise Exception("Квартира не найдена")
    for m in meter_repository.get_all():
        if m.serial_number.lower() == serial_number.lower():
            raise Exception("Счётчик с таким серийным номером уже существует")
    meter_repository.create(serial_number.strip(), type_.strip(), unit.strip(), apartment_id)


def delete_meter(meter_id: int) -> None:
    meter_repository.delete(meter_id)