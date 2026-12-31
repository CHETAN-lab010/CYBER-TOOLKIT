
#!/usr/bin/env python3

import os
import sys
from tools import network_tools, crypto_tools, password_tools

VERSION = "1.0.0"
DEVELOPER = "CHETAN"

BANNER = """
========================================
          CYBER-TOOLKIT
       PROFESSIONAL EDITION
========================================
       Created by CHETAN
========================================
"""

def clear():
    os.system("clear" if os.name == "posix" else "cls")

def pause():
    input("\n[+] Press Enter to continue...")

def menu():
    while True:
        clear()
        print(BANNER)
        print(f" Version : {VERSION}")
        print(f" Developer : {DEVELOPER}")
        print("----------------------------------------")
        print(" [1] DNS Lookup")
        print(" [2] Website HTTP Headers")
        print(" [3] Local Network Information")
        print(" [4] SHA256 / SHA512 Generator")
        print(" [5] Password Strength Checker")
        print(" [6] About Toolkit")
        print(" [0] Exit")
        print("----------------------------------------")

        choice = input("\nCHETAN@CYBER > ").strip()

        try:
            if choice == "1":
                network_tools.dns_lookup()
            elif choice == "2":
                network_tools.http_headers()
            elif choice == "3":
                network_tools.local_network_info()
            elif choice == "4":
                crypto_tools.hash_text()
            elif choice == "5":
                password_tools.check_password()
            elif choice == "6":
                print("\nCYBER-TOOLKIT")
                print("Professional Cybersecurity Utilities")
                print("Developer: Chetan")
                print("Version:", VERSION)
                print("Python-based Termux Toolkit")
                print("Use only with proper authorization.")
            elif choice == "0":
                print("\nGoodbye Chetan! Stay Safe.")
                sys.exit(0)
            else:
                print("\n[-] Invalid option!")

        except KeyboardInterrupt:
            print("\n[!] Operation cancelled.")
        except Exception as error:
            print("\n[!] Error:", error)

        pause()

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\n\nToolkit closed safely.")
