from cryptography.fernet import Fernet
from colorama import Fore, init
import os
import hashlib

# Initialize colorama
init(autoreset=True)

# Generate key
def generate_key():
    key = Fernet.generate_key()

    with open("secret.key", "wb") as key_file:
        key_file.write(key)

# Load key
def load_key():
    return open("secret.key", "rb").read()

# Encrypt file
def encrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        original = file.read()

    encrypted = fernet.encrypt(original)

    with open(filename, "wb") as encrypted_file:
        encrypted_file.write(encrypted)

    print(Fore.GREEN + "\nFile Protected Successfully!")

# Decrypt file
def decrypt_file(filename):
    key = load_key()
    fernet = Fernet(key)

    with open(filename, "rb") as enc_file:
        encrypted = enc_file.read()

    decrypted = fernet.decrypt(encrypted)

    with open(filename, "wb") as dec_file:
        dec_file.write(decrypted)

    print(Fore.CYAN + "\nFile Restored Successfully!")

# File hash checker
def file_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as f:
        while True:
            data = f.read(65536)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()

# Main Program
print(Fore.YELLOW + "=" * 70)
print(Fore.YELLOW + "         SECURE FILE PROTECTION UTILITY")
print(Fore.YELLOW + "=" * 70)

# Generate key if not exists
if not os.path.exists("secret.key"):
    generate_key()

print("\n1. Protect File")
print("2. Restore File")
print("3. Check File Integrity")

choice = input("\nEnter your choice: ")

filename = input("Enter file name with extension: ")

if not os.path.exists(filename):
    print(Fore.RED + "\nFile not found!")
    exit()

# Encrypt
if choice == "1":
    encrypt_file(filename)

# Decrypt
elif choice == "2":
    decrypt_file(filename)

# Integrity Check
elif choice == "3":
    hash_value = file_hash(filename)

    print(Fore.GREEN + "\nSHA-256 File Hash:")
    print(hash_value)

else:
    print(Fore.RED + "\nInvalid Choice")
    