"""Завдання 2: багаторівнева система контролю доступу."""

# Вхідні дані варіанта 4
USERS = {
    "ciso_office": {
        "role": "ciso",
        "clearance": 4,
        "department": "Executive",
        "active": True,
    },
    "threat_hunter": {
        "role": "threat_analyst",
        "clearance": 3,
        "department": "Threat Intel",
        "active": True,
    },
    "junior_dev": {
        "role": "junior_developer",
        "clearance": 2,
        "department": "Development",
        "active": True,
    },
    "visitor_acc": {
        "role": "visitor",
        "clearance": 1,
        "department": "Guest",
        "active": True,
    },
    "legacy_sys": {
        "role": "legacy",
        "clearance": 2,
        "department": "Legacy",
        "active": False,
    },
}
RESOURCES = [
    ("threat_intelligence", 4),
    ("malware_samples", 3),
    ("coding_guidelines", 2),
    ("visitor_wifi", 1),
    ("strategic_plans", 4),
    ("demo_environment", 1),
    ("risk_assessments", 3),
    ("crypto_keys", 4),
    ("api_documentation", 2),
    ("guest_portal", 1),
]
SECURITY_LEVELS = ("Guest", "Employee", "Privileged", "Executive")
BLOCKED_USERS = {"legacy_sys", "malicious_user", "expired_guest"}


def print_resources(resources, levels):
    """Вивести ресурси з текстовими назвами рівнів безпеки."""
    print(f"{'Ресурс':<22} | Рівень безпеки")
    print("-" * 40)
    for name, level in resources:
        # Рівні починаються з 1, а індекси кортежу - з 0
        print(f"{name:<22} | {levels[level - 1]}")


def check_access(username, resource_level, users, blocked):
    """Перевірити доступ і повернути пару (дозвіл, причина відмови)."""
    user = users.get(username)
    if user is None:
        return False, "User not found"
    if username in blocked:
        return False, "User is blocked"
    if not user["active"]:
        return False, "Account inactive"
    if user["clearance"] >= resource_level:
        return True, ""
    return False, "Insufficient clearance"


def print_access(username, resource, users, blocked):
    """Вивести результат перевірки одного користувача й ресурсу."""
    name, level = resource
    allowed, reason = check_access(username, level, users, blocked)
    decision = "ALLOW" if allowed else f"DENY ({reason})"
    print(f"user={username} resource={name} -> {decision}")


def main():
    """Запустити завдання 2."""
    print_resources(RESOURCES, SECURITY_LEVELS)
    print("\nПеревірка доступу:")
    for username in USERS:
        for resource in RESOURCES:
            print_access(username, resource, USERS, BLOCKED_USERS)

    print("\nКористувач, якого немає в системі:")
    print_access("malicious_user", RESOURCES[0], USERS, BLOCKED_USERS)


if __name__ == "__main__":
    main()
