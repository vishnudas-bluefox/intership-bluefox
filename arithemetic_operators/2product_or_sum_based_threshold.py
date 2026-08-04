"""
Write a function that accepts two integers. If their product is less than or equal to 1000, return the
product; otherwise return the sum.
"""

def product(var1, var2):
    return var1*var2;

def sum_of_two(var1, var2):
    return var1+var2;

def main():
    var1=int(input("Enter first number:"));
    var2=int(input("Enter second number:"));

    prod_res = product(var1, var2)

    if prod_res <= 1000:
        print(f"Product of {var1} * {var2} = {prod_res}")
    else:
        sum_res = sum_of_two(var1, var2)
        print(f"Sum of {var1} + {var2} = {sum_res}")
        


main()