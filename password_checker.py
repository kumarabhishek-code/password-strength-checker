"""
Password Strength Checker
Project with Abhi - Week 1

Day 1: First check - password length.
A password should be at least 8 characters long.
"""


def check_length(password):
    """Return 1 point if the password has at least 8 characters, else 0."""
    if len(password) >= 8:
        return 1
    return 0


def main():
    password = input("Enter a password to check: ")
    score = check_length(password)
    print(f"Length check score: {score}/1")
    if score == 1:
        print("Good: your password is at least 8 characters long.")
    else:
        print("Weak: your password is shorter than 8 characters.")


if __name__ == "__main__":
    main()
