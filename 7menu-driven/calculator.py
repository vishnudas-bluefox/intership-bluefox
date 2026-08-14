
def sum_of_two(var1, var2):
    return var1+var2;

def mul_of_two(var1, var2):
    return var1*var2;

def div_of_two(var1, var2):
    return var1/var2;

def sub_of_two(var1, var2):
    return var1-var2;

def factorial(num):
    pass

def main():
    
    select_option_message = """
    Select the operation:
    1. Sum
    2. Mul
    3. Div
    4. Sub
    5. Exit
    Enter your choice:
    """

    while True:
        num1 = int(input("Enter the first number: "))
        num2 = int(input("Enter the second number: "))
        choice = int(input(select_option_message))
        match choice:
            case 1:
                print(f"Sum of {num1} and {num2} is {sum_of_two(num1, num2)}")
            case 2:
                print(f"Mul of {num1} and {num2} is {mul_of_two(num1, num2)}")
            case 3:
                print(f"Div of {num1} and {num2} is {div_of_two(num1, num2)}")
            case 4:
                print(f"Sub of {num1} and {num2} is {sub_of_two(num1, num2)}")
            case _:
                print("Exiting...")
                exit()
main()

