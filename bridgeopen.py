"""
Bridgeopen - Open-source developer toolkit.
License: MIT
Version: 0.1.0
"""

import hashlib
import os
import getpass
import re


def file_hash(filepath):
    """Generate a SHA-256 file checksum."""
    sha256 = hashlib.sha256()

    with open(filepath, "rb") as file:
        for block in iter(lambda: file.read(65536), b""):
            sha256.update(block)

    return sha256.hexdigest()


def verify_file(filepath, expected_hash):
    """Verify a file against an expected checksum."""
    return file_hash(filepath) == expected_hash.strip().lower()


def password_strength(password):
    """Provide basic password strength feedback."""
    score = 0

    if len(password) >= 12:
        score += 1
    if len(password) >= 16:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[^a-zA-Z0-9]", password):
        score += 1

    if score <= 3:
        return "Weak"
    if score <= 4:
        return "Moderate"
    return "Strong by basic checks"


def file_info(filepath):
    """Display basic file information."""
    return {
        "Name": os.path.basename(filepath),
        "Size": os.path.getsize(filepath),
        "Extension": os.path.splitext(filepath)[1]
    }


def main():
    while True:
        print("\nBridgeopen v0.1.0")
        print("1. Generate file checksum")
        print("2. Verify file integrity")
        print("3. Check password strength")
        print("4. Display file information")
        print("5. Exit")

        choice = input("Select an option: ")

        try:
            if choice == "1":
                path = input("File path: ")
                print("SHA-256:", file_hash(path))

            elif choice == "2":
                path = input("File path: ")
                expected = input("Expected SHA-256: ")
                print("Match:", verify_file(path, expected))

            elif choice == "3":
                password = getpass.getpass("Password: ")
                print("Strength:", password_strength(password))
                print("This is a basic heuristic, not a security guarantee.")

            elif choice == "4":
                path = input("File path: ")
                for key, value in file_info(path).items():
                    print(f"{key}: {value}")

            elif choice == "5":
                print("Thank you for using Bridgeopen.")
                break

            else:
                print("Invalid option.")

        except OSError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
