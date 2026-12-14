"""Password strength checker (skeleton). Complete the TODOs.
Run: python password_checker.py
The password is read with getpass, so it is not shown, and it is never printed or saved.
"""
from getpass import getpass
from pathlib import Path


def load_common(path="common_passwords.txt"):
    """Return a set of common passwords in lower case (lines starting with # are skipped)."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return {line.strip().lower() for line in lines if line.strip() and not line.startswith("#")}


def check(password, common):
    """Return (label, score, advice) where advice is a list of specific tips."""
    advice = []
    score = 0
    # TODO: empty password and common-list check
    # TODO: length, lowercase, uppercase, digit, special character
    # TODO: runs of the same character
    # TODO: turn the score into "Weak", "Medium" or "Strong"
    label = "Weak"
    return label, score, advice


def main():
    common = load_common()
    password = getpass("Password (hidden): ")
    label, score, advice = check(password, common)
    print(f"Strength: {label} (score {score})")   # never print the password itself
    for tip in advice:
        print(" -", tip)


if __name__ == "__main__":
    main()
