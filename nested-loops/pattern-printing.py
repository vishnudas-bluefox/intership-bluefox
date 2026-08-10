"""Print a triangle pattern where row n repeats the number n, n times.
Sample: 1 / 2 2 / 3 3 3 / 4 4 4 4 / 5 5 5 5 5"""


def print_triangle_using_for_loop(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(i,end="")

        print("hgfhgfh")

def print_triangle_using_string(n):
    for i in range(1,n+1):
        print(str(i)*i, end="!")
        print("\n")

def main():
    n = int(input("Enter the number of rows: "))
    print_triangle_using_string(n)

main()

