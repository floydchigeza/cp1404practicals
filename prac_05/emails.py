"""
CP1404
"""

def get_name_from_email(email):
   #Extract a name from the given email address
    # Split before the '@', then replace '.' with spaces
    name_part = email.split('@')[0]
    parts = name_part.split('.')
    name = " ".join(parts).title()  # Capitalize each word
    return name


def main():
    #Main program to collect emails and names.
    email_to_name = {}
    email = input("Email: ")
    while email != "":
        name = get_name_from_email(email).strip()
        confirmation = input(f"Is your name {name}? (Y/n) ").strip().lower()
        if confirmation == "n":
            name = input("Name: ").title()
        email_to_name[email] = name
        email = input("Email: ").strip()

    # Print results
    print()
    for email, name in email_to_name.items():
        print(f"{name} ({email})")


if __name__ == "__main__":
        main()