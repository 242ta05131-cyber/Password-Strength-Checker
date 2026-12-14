# getpass notes

- In a terminal (Command Prompt, PowerShell, macOS Terminal, Linux) getpass hides the typing completely.
- In Google Colab, getpass shows a masked input box.
- Some IDE consoles cannot hide input. Python then warns "GetPassWarning: Can not control echo on the terminal"
  and the password IS visible. Run the script from a real terminal instead (python password_checker.py).
- Never print the password, never write it to a file or a log, and never put real passwords in your test table:
  use made-up ones like those in test_passwords.csv.
