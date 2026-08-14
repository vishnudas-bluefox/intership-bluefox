def groupping(words1):
    words2 = {}
    
    for word in words1:
        first = word[0] 
        if first not in  words2:
            words2[first] = []
        words2[first].append(word)
        
    print(words2)

def main() :
    words1 = (input("Enter the words: ")).split()
    result = groupping(words1)
    print(result)
    
main()

