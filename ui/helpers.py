def ask_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число")


def ask_float(prompt: str) -> float:
    while True:
        value = input(prompt).replace(",", ".")
        try:
            return float(value)
        except ValueError:
            print("Ошибка: введите число")


def ask_optional_int(prompt: str) -> int | None:
    value = input(prompt).strip()
    if not value:
        return None
    try:
        return int(value)
    except ValueError:
        print("Некорректный ввод, поле пропущено")
        return None