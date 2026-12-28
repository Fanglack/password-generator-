
import string
import secrets


def generate_password(length, use_digits=True, use_symbols=True):
    if length < 1:
        raise ValueError("Password length must be at least 1.")

    characters = string.ascii_letters

    if use_digits:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    return ''.join(secrets.choice(characters) for _ in range(length))


def main():
    print("\n=============================")
    print("      PASSWORD GENERATOR")
    print("=============================")

    try:
        length = int(input("Enter password length: "))

        use_digits = input("Include digits? (y/n): ").strip().lower() == 'y'
        use_symbols = input("Include symbols? (y/n): ").strip().lower() == 'y'

        password = generate_password(length, use_digits, use_symbols)

        print("\nGenerated Password:", password)

    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
