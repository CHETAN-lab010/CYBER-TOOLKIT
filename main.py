#!/usr/bin/env python3

from tools import network_tools, crypto_tools, password_tools

BANNER = """
====================================
          CYBER-TOOLKIT
       PROFESSIONAL EDITION
====================================
       Created by CHETAN
====================================
"""

def pause():
    input("\nPress Enter to continue...")

def menu():
    while True:
        print("\033[2J\033[H", end="")
        print(BANNER)
        print("[1] DNS Lookup")
        print("[2] Website HTTP Headers")
        print("[3] Local Network Info")
        print("[4] SHA256 / SHA512 Generator")
        print("[5] Password Strength Checker")
        print("[6] About Toolkit")
        print("[0] Exit")

        choice = input("\nCHETAN@CYBER > ")

        if choice == "1":
            network_tools.dns_lookup()
            pause()
        elif choice == "2":
            network_tools.http_headers()
            pause()
        elif choice == "3":
            network_tools.local_network_info()
            pause()
        elif choice == "4":
            crypto_tools.hash_text()
            pause()
        elif choice == "5":
            password_tools.check_password()
            pause()
        elif choice == "6":
            print("\nCYBER-TOOLKIT")
            print("Developer: Chetan")
            print("Professional Cybersecurity Utilities")
            pause()
        elif choice == "0":
            print("Goodbye Chetan!")
            break
        else:
            print("Invalid option!")
            pause()

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\nExited safely.")
