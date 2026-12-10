import string


def check_length(password):
    if len(password) < 8:
        return "Weak"
    elif len(password) < 12:
        return "Medium"
    else:
        return "Strong"


def has_uppercase(password):
    return any(char.isupper() for char in password)


def has_lowercase(password):
    return any(char.islower() for char in password)


def has_numbers(password):
    return any(char.isdigit() for char in password)


def has_special(password):
    return any(char in string.punctuation for char in password)


def calculate_score(password):
    score = 0

    if len(password) >= 8:
        score += 2

    if has_uppercase(password):
        score += 2

    if has_lowercase(password):
        score += 2

    if has_numbers(password):
        score += 2

    if has_special(password):
        score += 2

    return score


def password_strength(score):
    if score <= 4:
        return "Weak"
    elif score <= 8:
        return "Medium"
    else:
        return "Strong"


def is_common(password):
    with open("common_passwords.txt", "r") as file:
        passwords = file.read().splitlines()

    return password.lower() in passwords

def pattern_check(password):

    patterns = [
        "1234",
        "abcd",
        "qwerty",
        "admin",
        "password"
    ]

    for p in patterns:
        if p in password.lower():
            return True

    return False

def suggestions(password):

    tips = []

    if len(password) < 12:
        tips.append("Use at least 12 characters")

    if not has_uppercase(password):
        tips.append("Add uppercase letter")

    if not has_numbers(password):
        tips.append("Add numbers")

    if not has_special(password):
        tips.append("Add special characters")

    return tips


def check_strength(password):

    if len(password) < 8:
        return "Weak"

    elif len(password) < 12:
        return "Medium"

    else:
        return "Strong"
