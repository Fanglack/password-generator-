import string
import secrets

def generate_password(length, use_digits, use_symbols):
    characters = string.ascii_letters

    if use_digits:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation
    if not characters:
        raise ValueError("No characters selected!")

    password = ''.join(
        secrets.choice(characters) for _ in range(length)
    )
return password

def main():
    print("\n==============================")
    print("      PASSWORD GENERATOR")
    print("==============================")

    try:
        length = int(input("Enter password length: "))
        if length < 1:
            print("Password length must be at least 1.")
            return   
