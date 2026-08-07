def compare_numbers(num1, num2):
    if num1 > num2:
        return "greater"
    elif num1 < num2:
        return "less"
    else:
        return "equal"


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = compare_numbers(num1, num2)

    print(f"{num1} is {result} than {num2}")


main()