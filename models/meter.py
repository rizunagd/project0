from dataclasses import dataclass


@dataclass
class Meter:
    id: int
    serial_number: str
    type: str
    unit: str
    apartment_id: int