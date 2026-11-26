
import time

correct_password = "admin123"
max_attempts = 3

attempts = 0

while attempts < max_attempts:

    password = input("Enter your password: ")

    if password == correct_password:
        print("Login Successful!")
        break

    else:
        attempts += 1
        print("Incorrect Password!")

        remaining = max_attempts - attempts
        print("Attempts remaining:", remaining)

if attempts == max_attempts:
    print("Too many failed attempts!")
    print("Access temporarily blocked for 10 seconds.")

    time.sleep(10)

    print("You can try logging in again.")
