import string
import getpass
COMMON_PASSWORDS = {
    "password",
    "password123",
    "123456",
    "12345678",
    "qwerty",
    "admin",
    "letmein",
    "welcome"
}
def check_password(password):
    score = 0
    suggestions = []
    if len(password) >= 12:
        score += 1
    else:
        suggestions.append(
            "Increase password length to at least 12 characters."
        )
    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append(
            "Add at least one lowercase letter (a-z)."
        )
    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append(
            "Add at least one uppercase letter (A-Z)."
        )
    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append(
            "Add at least one digit (0-9)."
        )
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        suggestions.append(
            "Add at least one special character (!, @, #, etc.)."
        )
    is_common = password.lower() in COMMON_PASSWORDS

    if not is_common:
        score += 1
    else:
        suggestions.append(
            "Avoid common passwords. Choose a unique password."
        )
    has_repeated = any(
        password[i] == password[i + 1] ==
        password[i + 2] == password[i + 3]
        for i in range(len(password) - 3)
    )
    if not has_repeated:
        score += 1
    else:
        suggestions.append(
            "Avoid 4 or more consecutive identical characters."
        )
    if is_common or has_repeated or score <= 3:
        strength = "Weak"
    elif score <= 6:
        strength = "Medium"
    else:
        strength = "Strong"
    return strength, score, suggestions
print("\n===== PASSWORD STRENGTH CHECKER =====")
password = getpass.getpass("Enter your password: ")
strength, score, suggestions = check_password(password)
print("\nPassword Strength:", strength)
print("Score:", score, "/ 7")
if suggestions:
    print("\nSuggestions to improve your password:")
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("\nExcellent! Your password meets all the checks.")