# #            0,     1
test_list = ["even", "odd"]

while True:
    number=int(input("Enter a number: "))
    print(test_list[number % 2])



# second approach

while True:
    number = int(input("Enter a number: "))

    result = "You are an even" if number % 2 == 0 else "You are a odd"
    

    print(result)
