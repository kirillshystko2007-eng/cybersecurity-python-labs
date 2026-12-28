"""Завдання 1: комплексний аналізатор надійності паролів."""

import random
import string

# Вхідні дані варіанта 4
PASSWORDS = [
    "Security@2023",
    "pass",
    "MyStr0ng#Key",
    "root",
    "Advanc3d@Pass",
    "user",
    "Protec7!Pass",
    "1234",
    "Elite@Secur1ty",
    "admin123",
]
CRITERIA = {
    "min_length": 7,
    "require_digits": True,
    "require_upper": True,
    "require_special": True,
}
FORBIDDEN_PASSWORDS = {
    "pass",
    "root",
    "user",
    "1234",
    "admin123",
    "password",
}

DUPLICATES_COUNT = 3
EXTRA_LENGTH = 4


def add_duplicates(passwords, count=DUPLICATES_COUNT):
    """Повернути новий список, у кінець якого додано випадкові дублікати."""
    indexes = random.sample(range(len(passwords)), count)
    return passwords + [passwords[index] for index in indexes]


def find_groups(password):
    """Визначити, які групи символів є в паролі."""
    return {
        "digits": any(char.isdigit() for char in password),
        "upper": any(char.isupper() for char in password),
        "special": any(char in string.punctuation for char in password),
        "lower": any(char.islower() for char in password),
    }


def evaluate_password(password, all_passwords, criteria, forbidden):
    """Оцінити надійність одного пароля."""
    min_length = criteria["min_length"]
    if password in forbidden or len(password) < min_length:
        return "Заборонений"

    groups = find_groups(password)
    required = [
        name
        for name in ("digits", "upper", "special")
        if criteria[f"require_{name}"]
    ]
    if all(groups[name] for name in required):
        is_long = len(password) >= min_length + EXTRA_LENGTH
        is_unique = all_passwords.count(password) == 1
        if is_long and is_unique:
            return "Дуже сильний"
        return "Сильний"

    # Довжина достатня, але виконано не всі критерії
    if sum(groups.values()) >= 2:
        return "Середній"
    return "Слабкий"


def print_report(passwords, criteria, forbidden):
    """Вивести результати аналізу у вигляді таблиці."""
    line = "-" * 68
    print(line)
    print(
        f"{'№':>2} | {'Пароль':<15} | {'Довж.':>5} | "
        f"{'Цифра':^5} | {'Вел.':^4} | {'Спец.':^5} | "
        f"{'Разів':^5} | Оцінка"
    )
    print(line)
    for number, password in enumerate(passwords, start=1):
        groups = find_groups(password)
        marks = {name: "+" if ok else "-" for name, ok in groups.items()}
        result = evaluate_password(password, passwords, criteria, forbidden)
        print(
            f"{number:>2} | {password:<15} | {len(password):>5} | "
            f"{marks['digits']:^5} | {marks['upper']:^4} | "
            f"{marks['special']:^5} | "
            f"{passwords.count(password):^5} | {result}"
        )
    print(line)


def main():
    """Запустити завдання 1."""
    passwords = add_duplicates(PASSWORDS)
    print("Додані дублікати:", ", ".join(passwords[len(PASSWORDS) :]))
    print_report(passwords, CRITERIA, FORBIDDEN_PASSWORDS)


if __name__ == "__main__":
    main()
