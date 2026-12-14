import getpass
import csv
import re
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
def load_common_passwords():
    file_path = BASE_DIR / "common_passwords.txt"
    with open(file_path, "r", encoding="utf-8") as file:
        return {
            line.strip().lower()
            for line in file
            if line.strip() and not line.strip().startswith("#")
        }
COMMON_PASSWORDS = load_common_passwords()
def check_password(password):
    score = 0
    suggestions = []
    if not password:
        return "Weak", 0, ["Enter a password."]
    if password.lower() in COMMON_PASSWORDS:
        return "Weak", 0, [
            "This password is on the list of very common passwords; attackers try these first."
        ]
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        suggestions.append(
            f"Use at least 12 characters (yours has {len(password)})."
        )
    else:
        suggestions.append(
            f"Use at least 8 characters (yours has {len(password)})."
        )
    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")
    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")
    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("Add a digit.")
    if any(not char.isalnum() for char in password):
        score += 1
    else:
        suggestions.append("Add a special character.")
    if re.search(r"(.)\1{2,}", password):
        score -= 1
        suggestions.append(
            "Avoid 3 or more consecutive identical characters."
        )
    score = max(0, score)
    if score == 6:
        strength = "Strong"
    elif score >= 4:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, score, suggestions
def main():
    print("\n===== PASSWORD STRENGTH CHECKER =====")
    password = getpass.getpass("Enter your password: ")
    strength, score, suggestions = check_password(password)
    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 6")
    if suggestions:
        print("\nSuggestions to improve your password:")
        for suggestion in suggestions:
            print("-", suggestion)
    else:
        print("\nExcellent! Your password meets all the checks.")
if __name__ == "__main__":
    main()