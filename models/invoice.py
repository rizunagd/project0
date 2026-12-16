from dataclasses import dataclass

STATUS_UNPAID = "unpaid"
STATUS_PAID = "paid"
STATUS_NAMES = {STATUS_UNPAID: "Не оплачена", STATUS_PAID: "Оплачена"}


@dataclass
class Invoice:
    id: int
    apartment_id: int
    period: str
    amount: float
    status: str
    # служебное поле для отображения
    apartment_number: str | None = None

    @property
    def status_name(self) -> str:
        return STATUS_NAMES.get(self.status, self.status)