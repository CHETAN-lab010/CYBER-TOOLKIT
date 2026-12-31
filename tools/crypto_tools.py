import hashlib


def hash_text():
    print("\n===== HASH GENERATOR =====")

    text = input("Enter text: ")

    print("\n[1] SHA256")
    print("[2] SHA512")

    choice = input("\nSelect algorithm: ")

    if choice == "1":
        result = hashlib.sha256(
            text.encode()
        ).hexdigest()

        print("\nSHA256:", result)

    elif choice == "2":
        result = hashlib.sha512(
            text.encode()
        ).hexdigest()

        print("\nSHA512:", result)

    else:
        print("Invalid selection!")


def verify_hash():
    print("\n===== HASH VERIFIER =====")

    text = input("Enter original text: ")
    expected = input("Enter expected SHA256 hash: ")

    actual = hashlib.sha256(
        text.encode()
    ).hexdigest()

    if actual.lower() == expected.strip().lower():
        print("\nHash matched!")
    else:
        print("\nHash does not match!")
