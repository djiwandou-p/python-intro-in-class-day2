CORRECT_PIN = "1234"
MAX_ATTEMPTS = 3

attempts = 0

print("Welcome to PythonBank ATM")

while attempts < MAX_ATTEMPTS:
    pin = input("Enter your PIN: ")
    attempts += 1

    if pin == CORRECT_PIN:
        print("Access granted! Welcome.")
        break

    remaining = MAX_ATTEMPTS - attempts
    print(f"Incorrect PIN. {remaining} attempt(s) remaining.")

    if remaining == 1:
        print("Last attempt!")
else:
    print("Card locked. Please visit a branch.")