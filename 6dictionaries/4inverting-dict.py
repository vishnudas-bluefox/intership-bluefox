def invert_key_value(word):
    print(f"{word}\n")
    
    word2 = {}
    for key,value in word.items():
        print(f"Key: {key} | value: {value}")
        word2[value] = key
    return word2
    
def main() :
    word = {
        
        "a" : 1,
        "b" : 2,
        "c" : 3,
        "d" : 4
    }
    result = invert_key_value(word)
    print(result)
    
main()
