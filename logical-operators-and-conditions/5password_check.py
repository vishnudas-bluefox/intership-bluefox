# password check program not best implementation but reffer for conceptual understanding


class PasswordErrors:
    length = "length"
    digit = "digit"
    uppercase = "uppercase"


def check_password(password):

    failed = []
    
    if len(password) < 8:
        failed.append(PasswordErrors.length)

    for ch in password:
        if not ch.isdigit() and PasswordErrors.digit not in failed:
            failed.append(PasswordErrors.digit)
        if not ch.isupper() and PasswordErrors.uppercase not in failed:
            failed.append(PasswordErrors.uppercase)

    if failed:
        print(f"the failds are: {failed}")
        return True
    print("Password is valid")



def main():

    password = input("Enter password: ")

    check_password(password)


main()
