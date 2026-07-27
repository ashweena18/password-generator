

import random
import string


def generate_password(length):
    """Generate a random password of the given length using
    uppercase letters, lowercase letters, and digits."""
    characters = string.ascii_letters + string.digits  # letters + numbers
    password = "".join(random.choice(characters) for _ in range(length))
    return password


def main():
    print("=== Random Password Generator ===")

    while True:
        user_input = input("Enter desired password length (e.g., 8): ")
        if user_input.isdigit() and int(user_input) > 0:
            length = int(user_input)
            break
        else:
            print("Please enter a valid positive number.")

    password = generate_password(length)
    print(f"\nYour generated password is: {password}")


if __name__ == "__main__":
    main()