
import string
import secrets

def generate_password(length, use_digits, use_symbols):
    char = string.ascii_letters

    # if use_digits:
    #     char += string.digits

    if use_symbols:
        char += string.punctuation

    if not char:
        raise ValueError("No characters selected!")

    password = ''.join(
        secrets.choice(char) for _ in range(length)
    )

    return password


def main():
    print("\n=============================")
    print("      PASSWORD GENERATOR")
    print("=============================")

    try:
        length = int(input("Enter password length: "))

        if length < 1:
            print("Password length must be at least 1.")
            return

        use_digits = input("Include digits? (y/n): ").lower() == 'y'

        use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

        password = generate_password(
            length, use_digits, use_symbols
        )

        print("\nGenerated Password:", password)

    except ValueError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
