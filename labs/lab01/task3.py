"""Завдання 3: хешування паролів, CSV-база та JSON-журнал."""

import csv
import functools
import hashlib
import hmac
import json
import os
import sys
from datetime import datetime

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
)

from shared.student import VARIANT_NUMBER

# Параметри варіанта 4
HASH_ALGORITHM = "sha512"
MIN_PASSWORD_LENGTH = 14

PERSONAL_SALT = str(VARIANT_NUMBER).zfill(5)

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
USERS_FILE = os.path.join(DATA_DIR, "users.csv")
LOG_FILE = os.path.join(DATA_DIR, "log.json")

# Навчальні облікові записи, у реальних системах паролі в коді не зберігають
users_to_register = (
    ("kyrylo", "Lviv@Polytech2026"),
    ("olena", "Sonyachnyi#Den7"),
    ("andrii", "Kyiv!Metro_1960"),
    ("maria", "Kava+Moloko=100"),
    ("taras", "Hoverla&2061metr"),
    ("iryna", "Bibl1oteka*Knyh"),
    ("bohdan", "Shvydkyi$Potiah9"),
    ("sofia", "Zymovyi?Lis2025"),
    ("maksym", "Tryzub%Synii_24"),
    ("daryna", "Chorne~More_77"),
)

users_db = []


class ValidationError(Exception):
    """Пароль не відповідає вимогам безпеки."""


def generate_hash(password: str, salt: str = "00000") -> str:
    """Повернути шістнадцятковий хеш пароля, з'єднаного із сіллю."""
    if not password or not salt:
        raise ValueError("Пароль і сіль не можуть бути порожніми")
    if len(password) < MIN_PASSWORD_LENGTH:
        raise ValidationError(
            f"Пароль коротший за {MIN_PASSWORD_LENGTH} символів"
        )
    data = (password + salt).encode("utf-8")
    return hashlib.new(HASH_ALGORITHM, data).hexdigest()


def create_user(username, password):
    """Повернути кортеж (логін, хеш пароля)."""
    return username, generate_hash(password, PERSONAL_SALT)


def create_users(users_list):
    """Створити CSV-файл із логінами та хешами паролів."""
    records = [create_user(name, password) for name, password in users_list]
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(USERS_FILE, "w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(records)


def read_users():
    """Зчитати користувачів із CSV-файлу у список кортежів."""
    with open(USERS_FILE, newline="", encoding="utf-8") as file:
        return [tuple(row) for row in csv.reader(file) if row]


def print_users(users):
    """Вивести базу користувачів у вигляді таблиці."""
    print(f"{'№':>2} | {'Логін':<8} | Хеш {HASH_ALGORITHM} (початок)")
    print("-" * 60)
    for number, (username, password_hash) in enumerate(users, start=1):
        print(f"{number:>2} | {username:<8} | {password_hash[:40]}...")


def write_log(entry):
    """Додати запис до JSON-журналу."""
    os.makedirs(DATA_DIR, exist_ok=True)
    try:
        with open(LOG_FILE, encoding="utf-8") as file:
            entries = json.load(file)
    except FileNotFoundError:
        entries = []
    entries.append(entry)
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump(entries, file, ensure_ascii=False, indent=4)


def log_event(func):
    """Записати кожен виклик функції входу в журнал."""

    @functools.wraps(func)
    def wrapper(username, password, *args, **kwargs):
        result = "failure"
        try:
            success = func(username, password, *args, **kwargs)
            if success:
                result = "success"
            return success
        finally:
            # Пароль навмисно не потрапляє в журнал
            write_log(
                {
                    "event": func.__name__,
                    "user": username,
                    "result": result,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "args": list(args),
                    "kwargs": kwargs,
                }
            )

    return wrapper


@log_event
def login(username: str, password: str) -> bool:
    """Перевірити логін і пароль користувача."""
    if not username or not password:
        raise ValueError("Логін і пароль не можуть бути порожніми")
    password_hash = generate_hash(password, PERSONAL_SALT)
    for saved_name, saved_hash in users_db:
        if saved_name == username:
            return hmac.compare_digest(saved_hash, password_hash)
    return False


def try_login(username, password):
    """Виконати вхід і показати результат або причину помилки."""
    try:
        success = login(username, password)
        message = "вхід виконано" if success else "невірний логін або пароль"
    except ValidationError as error:
        message = f"ValidationError: {error}"
    except ValueError as error:
        message = f"ValueError: {error}"
    print(f"{username or '(порожній)':<10} -> {message}")


def main():
    """Запустити завдання 3."""
    try:
        print(f"Алгоритм: {HASH_ALGORITHM}, сіль: {PERSONAL_SALT}")
        create_users(users_to_register)
        users_db[:] = read_users()
        print_users(users_db)

        print("\nСпроби входу:")
        try_login("kyrylo", "Lviv@Polytech2026")
        try_login("kyrylo", "Lviv@Polytech2025")
        try_login("hacker", "Lviv@Polytech2026")
        try_login("olena", "short")
        try_login("", "Lviv@Polytech2026")
    except FileNotFoundError as error:
        print(f"Файл не знайдено: {error.filename}")
    except PermissionError as error:
        print(f"Немає прав доступу до файлу: {error.filename}")
    except IOError as error:
        print(f"Помилка роботи з файлом: {error}")
    except ValidationError as error:
        print(f"Пароль не пройшов перевірку: {error}")
    except ValueError as error:
        print(f"Некоректні дані: {error}")


if __name__ == "__main__":
    main()
