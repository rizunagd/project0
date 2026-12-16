from dataclasses import dataclass


@dataclass
class Reading:
    id: int
    meter_id: int
    value: float
    period: str
    # служебные поля для отображения (в БД отсутствуют)
    meter_type: str | None = None
    serial_number: str | None = None