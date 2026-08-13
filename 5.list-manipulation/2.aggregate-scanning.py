def find_values(numbers):

    largest = numbers[0]
    smallest = numbers[0]

    for number in numbers:
        if number > largest:
            largest = number
        if number < smallest:
            smallest = number
    return largest, smallest

def main():

    numbers = [45, 2, 89, 12, 7, 41, 3, 79, 121, 17]
    largest, smallest = find_values(numbers)
    print("Largest:", largest)
    print("Smallest:", smallest)

main()