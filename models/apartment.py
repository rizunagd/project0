from dataclasses import dataclass


@dataclass
class Apartment:
    id: int
    number: str
    address: str
    area: float | None
    user_id: int | None = None