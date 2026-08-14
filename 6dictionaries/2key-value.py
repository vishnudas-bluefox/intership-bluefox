def square_dict(start, end):
    square = {}
    for i in range(start, end):
        square[i] = i*i
    return square
    

def main() :
    result =square_dict(1,11)
    print(result)
    
main()