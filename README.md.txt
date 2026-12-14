# Password Strength Checker
## Project Description
A Python-based Password Strength Checker developed as part of the VirtualWorks Cyber Security Internship.
The application evaluates password strength and provides suggestions to improve password security.
## Features
- Checks password length.
- Detects lowercase and uppercase letters.
- Checks digits and special characters.
- Identifies common passwords using a list of 124 passwords.
- Detects three or more consecutive identical characters.
- Assigns password scores from 0 to 6.
- Classifies passwords as Weak, Medium, or Strong.
- Provides suggestions to improve password strength.
- Uses getpass to hide password input.
## Technologies Used
- Python 3
- CSV
- Regular Expressions
- unittest
- getpass
## Scoring Scheme
| Condition | Points |
|---|---:|
| Length >= 12 | +2 |
| Length 8-11 | +1 |
| Lowercase letter | +1 |
| Uppercase letter | +1 |
| Digit | +1 |
| Special character | +1 |
| Three or more identical consecutive characters | -1 |
| Common password | 0 (Weak) |
### Password Classification
- 0-3: Weak
- 4-5: Medium
- 6: Strong
## Project Structure
```text
Password-Strength-Checker/
|
|-- password_checker.py
|-- test_checker.py
|-- test_passwords.csv
|-- common_passwords.txt
|-- scoring_scheme.md
|-- getpass_notes.md
|-- README.md
```
## How to Run
1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:
```bash
python password_checker.py
```
5. Enter a sample password.
## How to Run Automated Tests
Run the following command:
```bash
python -m unittest test_checker.py -v
```
The test program checks all 21 test cases from the CSV dataset and verifies the common password list and empty password handling.
## Test Results
All 21 CSV test cases are expected to pass.
Additional tests verify the common password list and empty password handling.
## DISCUSS Questions
### 1. Why does a long all-lowercase passphrase score low?
A long passphrase may provide good security because of its length, but this checker awards points for different character types. Therefore, a long lowercase-only passphrase can receive a low score.
The checker could be improved by estimating password entropy and guessing difficulty instead of relying only on character types.
### 2. Why can Abcdefghijk1! still be predictable?
This password meets all the character requirements, but it contains an obvious alphabetical sequence.
A better password checker should detect predictable patterns, dictionary words and keyboard sequences. It could also use password-strength estimation tools to evaluate guessing difficulty.
## Limitations
This project uses simple rule-based scoring. It does not measure actual password entropy or compare passwords against databases of leaked credentials.
## Author
Python Programming Project