"""Головний файл лабораторної роботи №1."""

import os
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
)

from labs.lab01 import task1, task2, task3
from shared.student import GROUP_NAME, STUDENT_NAME, VARIANT_NUMBER


def print_title(text):
    """Вивести заголовок завдання."""
    print(f"\n{'=' * 68}\n{text}\n{'=' * 68}")


def main():
    """Запустити всі завдання лабораторної роботи."""
    print("Лабораторна робота №1")
    print(f"Студент: {STUDENT_NAME}, група {GROUP_NAME}")
    print(f"Варіант: {VARIANT_NUMBER}")

    print_title("Завдання 1. Аналізатор надійності паролів")
    task1.main()
    print_title("Завдання 2. Система контролю доступу")
    task2.main()
    print_title("Завдання 3. Хешування, CSV-база та журнал")
    task3.main()


if __name__ == "__main__":
    main()
