from models.reading import Reading
from repositories import reading_repository, meter_repository


def get_by_apartment(apartment_id: int) -> list[Reading]:
    return reading_repository.get_by_apartment(apartment_id)


def submit_reading(meter_id: int, value: float, period: str) -> None:
    if not meter_repository.get_by_id(meter_id):
        raise Exception("Счётчик не найден")
    if value < 0:
        raise Exception("Показание не может быть отрицательным")
    if not period.strip():
        raise Exception("Период обязателен (формат ГГГГ-ММ)")
    if reading_repository.get_by_meter_and_period(meter_id, period):
        raise Exception("Показания за этот период уже переданы")
    reading_repository.create(meter_id, value, period)