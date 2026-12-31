import math
import string


def check_password():
    print("\n===== PASSWORD STRENGTH CHECKER =====")

    password = input("Enter password: ")

    if not password:
        print("Password cannot be empty!")
        return

    pool = 0

    if any(c.islower() for c in password):
        pool += 26

    if any(c.isupper() for c in password):
        pool += 26

    if any(c.isdigit() for c in password):
        pool += 10

    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)

    entropy = len(password) * math.log2(pool) if pool else 0

    print("\nPassword Length:", len(password))
    print("Estimated Entropy:", round(entropy, 2), "bits")

    if len(password) < 8 or entropy < 35:
        print("Strength: WEAK")
    elif entropy < 60:
        print("Strength: MODERATE")
    elif entropy < 80:
        print("Strength: STRONG")
    else:
        print("Strength: VERY STRONG")

    print("\nNote: Password is checked locally.")
