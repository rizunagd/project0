from models.invoice import Invoice, STATUS_PAID
from repositories import invoice_repository, apartment_repository


def get_by_apartment(apartment_id: int) -> list[Invoice]:
    return invoice_repository.get_by_apartment(apartment_id)


def get_all() -> list[Invoice]:
    return invoice_repository.get_all()


def create_invoice(apartment_id: int, period: str, amount: float) -> None:
    if not apartment_repository.get_by_id(apartment_id):
        raise Exception("Квартира не найдена")
    if amount <= 0:
        raise Exception("Сумма должна быть положительной")
    if not period.strip():
        raise Exception("Период обязателен")
    invoice_repository.create(apartment_id, period.strip(), amount)


def pay_invoice(invoice_id: int) -> None:
    invoice = invoice_repository.get_by_id(invoice_id)
    if not invoice:
        raise Exception("Квитанция не найдена")
    if invoice.status == STATUS_PAID:
        raise Exception("Квитанция уже оплачена")
    invoice_repository.set_status(invoice_id, STATUS_PAID)


def recalculate(invoice_id: int, new_amount: float) -> None:
    invoice = invoice_repository.get_by_id(invoice_id)
    if not invoice:
        raise Exception("Квитанция не найдена")
    if new_amount <= 0:
        raise Exception("Сумма должна быть положительной")
    invoice_repository.update(invoice_id, invoice.apartment_id, invoice.period,
                              new_amount, invoice.status)