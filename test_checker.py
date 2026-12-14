
import unittest
import csv
from pathlib import Path

from password_checker import check_password, COMMON_PASSWORDS

BASE_DIR = Path(__file__).resolve().parent


class TestPasswordChecker(unittest.TestCase):

    def test_all_21_csv_cases(self):
        file_path = BASE_DIR / "test_passwords.csv"

        with open(file_path, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            rows = list(reader)

        self.assertEqual(len(rows), 21)

        for row in rows:
            with self.subTest(password=row["password"]):
                password = row["password"]

                expected_label = row["label_with_example_scheme"]
                expected_score = int(row["score"])

                actual_label, actual_score, suggestions = (
                    check_password(password)
                )

                self.assertEqual(actual_score, expected_score)
                self.assertEqual(actual_label, expected_label)

    def test_common_password_list(self):
        self.assertEqual(len(COMMON_PASSWORDS), 124)

    def test_empty_password(self):
        strength, score, suggestions = check_password("")

        self.assertEqual(strength, "Weak")
        self.assertEqual(score, 0)
        self.assertIn("Enter a password.", suggestions)


if __name__ == "__main__":
    unittest.main(verbosity=2)
