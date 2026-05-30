import random
import string

def generate_password(length=12):
    # Character sets
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special = string.punctuation

    # Combine all characters
    all_chars = uppercase + lowercase + digits + special

    # Ensure password has at least one of each type
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(special)
    ]

    # Fill the rest with random choices
    password += random.choices(all_chars, k=length - 4)

    # Shuffle to avoid predictable order
    random.shuffle(password)

    return "".join(password)

def main():
    print("🔐 Secure Password Generator")
    try:
        length = int(input("Enter desired password length (min 8): "))
        if length < 8:
            print("⚠️ Password length too short. Using default length 12.")
            length = 12
        password = generate_password(length)
        print(f"✅ Your secure password: {password}")
    except ValueError:
        print("⚠️ Invalid input. Please enter a number.")

if __name__ == "__main__":
    main()