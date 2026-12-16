from models.user import ROLE_RESIDENT, ROLE_UK_ADMIN, ROLE_RSO_ADMIN
from services import (
    user_service, apartment_service, meter_service,
    reading_service, invoice_service,
)
from ui.helpers import ask_int, ask_float, ask_optional_int


# ---------- Общие меню ----------

def invoices_menu(apartment_id: int):
    while True:
        print("\n--- Квитанции ---")
        print("1. Просмотреть квитанции")
        print("2. Оплатить квитанцию")
        print("0. Назад")
        choice = input("Выберите действие: ")
        if choice == "1":
            invoices = invoice_service.get_by_apartment(apartment_id)
            if not invoices:
                print("Квитанций нет")
            for inv in invoices:
                print(f"#{inv.id} | {inv.period} | {inv.amount:.2f} руб. | {inv.status_name}")
        elif choice == "2":
            invoice_id = ask_int("ID квитанции: ")
            try:
                invoice_service.pay_invoice(invoice_id)
                print("Квитанция оплачена")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == "0":
            break


def readings_menu(apartment_id: int):
    while True:
        print("\n--- Показания счётчиков ---")
        print("1. Передать показания")
        print("2. История показаний")
        print("0. Назад")
        choice = input("Выберите действие: ")
        if choice == "1":
            meters = meter_service.get_by_apartment(apartment_id)
            if not meters:
                print("У квартиры нет счётчиков")
                continue
            for m in meters:
                print(f"#{m.id} | {m.serial_number} | {m.type} ({m.unit})")
            meter_id = ask_int("ID счётчика: ")
            value = ask_float("Показание: ")
            period = input("Период (ГГГГ-ММ): ")
            try:
                reading_service.submit_reading(meter_id, value, period)
                print("Показания сохранены")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == "2":
            readings = reading_service.get_by_apartment(apartment_id)
            if not readings:
                print("Показаний нет")
            for r in readings:
                print(f"#{r.id} | {r.serial_number} ({r.meter_type}) | "
                      f"{r.value} | {r.period}")
        elif choice == "0":
            break


# ---------- Житель ----------

def resident_menu(user):
    apartment = apartment_service.get_by_user_id(user.id)
    if not apartment:
        print("За вами не закреплена квартира. Обратитесь в УК.")
        return

    while True:
        print(f"\n===== Личный кабинет ({user.full_name}) =====")
        print(f"Квартира: {apartment.number} ({apartment.address})")
        print("1. Квитанции")
        print("2. Показания счётчиков")
        print("3. Запросить перерасчёт")
        print("0. Выход")
        choice = input("Выберите действие: ")
        if choice == "1":
            invoices_menu(apartment.id)
        elif choice == "2":
            readings_menu(apartment.id)
        elif choice == "3":
            invoices = invoice_service.get_by_apartment(apartment.id)
            if not invoices:
                print("Квитанций нет")
                continue
            for inv in invoices:
                print(f"#{inv.id} | {inv.period} | {inv.amount:.2f} | {inv.status_name}")
            invoice_id = ask_int("ID квитанции для перерасчёта: ")
            print("Заявка на перерасчёт отправлена (демо).")
        elif choice == "0":
            break


# ---------- Администратор УК ----------

def uk_admin_menu(user):
    while True:
        print(f"\n===== Администратор УК ({user.login}) =====")
        print("1. Пользователи")
        print("2. Квартиры")
        print("3. Счётчики")
        print("4. Квитанции")
        print("0. Выход")
        choice = input("Выберите действие: ")
        if choice == "1":
            uk_users_menu()
        elif choice == "2":
            uk_apartments_menu()
        elif choice == "3":
            uk_meters_menu()
        elif choice == "4":
            uk_invoices_menu()
        elif choice == "0":
            break


def uk_users_menu():
    while True:
        print("\n--- Пользователи ---")
        print("1. Список пользователей")
        print("2. Добавить пользователя")
        print("3. Удалить пользователя")
        print("0. Назад")
        choice = input("Выберите действие: ")
        if choice == "1":
            for u in user_service.get_all():
                print(f"#{u.id} | {u.full_name} | {u.login} | {u.role_name}")
        elif choice == "2":
            full_name = input("ФИО: ")
            passport = input("Паспорт: ")
            address = input("Адрес: ")
            login_value = input("Логин: ")
            password_value = input("Пароль: ")
            role = input("Роль (resident/uk_admin/rso_admin): ")
            try:
                user_service.create_user(full_name, passport, address,
                                         login_value, password_value, role)
                print("Пользователь создан")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == "3":
            user_id = ask_int("ID пользователя: ")
            try:
                user_service.delete_user(user_id)
                print("Пользователь удалён")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == "0":
            break


def uk_apartments_menu():
    while True:
        print("\n--- Квартиры ---")
        print("1. Список квартир")
        print("2. Добавить квартиру")
        print("3. Удалить квартиру")
        print("0. Назад")
        choice = input("Выберите действие: ")
        if choice == "1":
            for a in apartment_service.get_all():
                print(f"#{a.id} | {a.number} | {a.address} | {a.area} м² | user_id={a.user_id}")
        elif choice == "2":
            number = input("Лицевой счёт: ")
            address = input("Адрес: ")
            area = ask_float("Площадь: ")
            user_id = ask_optional_int("ID пользователя (Enter — пропустить): ")
            try:
                apartment_service.create_apartment(number, address, area, user_id)
                print("Квартира добавлена")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == "3":
            apartment_id = ask_int("ID квартиры: ")
            try:
                apartment_service.delete_apartment(apartment_id)
                print("Квартира удалена")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == "0":
            break


def uk_meters_menu():
    while True:
        print("\n--- Счётчики ---")
        print("1. Счётчики квартиры")
        print("2. Добавить счётчик")
        print("3. Удалить счётчик")
        print("0. Назад")
        choice = input("Выберите действие: ")
        if choice == "1":
            apartment_id = ask_int("ID квартиры: ")
            for m in meter_service.get_by_apartment(apartment_id):
                print(f"#{m.id} | {m.serial_number} | {m.type} ({m.unit})")
        elif choice == "2":
            serial = input("Серийный номер: ")
            type_ = input("Тип: ")
            unit = input("Единица измерения: ")
            apartment_id = ask_int("ID квартиры: ")
            try:
                meter_service.create_meter(serial, type_, unit, apartment_id)
                print("Счётчик добавлен")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == "3":
            meter_id = ask_int("ID счётчика: ")
            try:
                meter_service.delete_meter(meter_id)
                print("Счётчик удалён")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == "0":
            break


def uk_invoices_menu():
    while True:
        print("\n--- Квитанции ---")
        print("1. Все квитанции")
        print("2. Выставить квитанцию")
        print("3. Перерасчёт квитанции")
        print("0. Назад")
        choice = input("Выберите действие: ")
        if choice == "1":
            for inv in invoice_service.get_all():
                print(f"#{inv.id} | {inv.apartment_number} | {inv.period} | "
                      f"{inv.amount:.2f} | {inv.status_name}")
        elif choice == "2":
            apartment_id = ask_int("ID квартиры: ")
            period = input("Период (ГГГГ-ММ): ")
            amount = ask_float("Сумма: ")
            try:
                invoice_service.create_invoice(apartment_id, period, amount)
                print("Квитанция выставлена")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == "3":
            invoice_id = ask_int("ID квитанции: ")
            new_amount = ask_float("Новая сумма: ")
            try:
                invoice_service.recalculate(invoice_id, new_amount)
                print("Перерасчёт выполнен")
            except Exception as e:
                print(f"Ошибка: {e}")
        elif choice == "0":
            break


# ---------- Администратор РСО ----------

def rso_admin_menu(user):
    while True:
        print(f"\n===== Администратор РСО ({user.login}) =====")
        print("1. Данные о потреблении ресурсов")
        print("0. Выход")
        choice = input("Выберите действие: ")
        if choice == "1":
            apartment_id = ask_int("ID квартиры: ")
            readings = reading_service.get_by_apartment(apartment_id)
            if not readings:
                print("Данных нет")
            for r in readings:
                print(f"{r.period} | {r.meter_type} ({r.serial_number}) | {r.value}")
        elif choice == "0":
            break