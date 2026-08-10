"""
Starting from a positive integer, repeatedly apply: 
if even, divide by 2; if odd, multiply by 3 and add 1.
Count the steps until the value reaches 1.

"""

def steps_counter(num):
    steps = 0
    # while condition
    while num != 1:
        steps += 1
        if num % 2 == 0:
            print("the number is even")
            num = num // 2 
        else:
            print("The nuber is odd")
            num = num * 3 + 1 
    else:
        print(f"Steps: {steps}")

def main() :
    num = int(input("Enter the number: "))
    steps_counter(num)
           
main()




