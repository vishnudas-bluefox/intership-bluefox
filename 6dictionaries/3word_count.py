def word_count(sentence):
    words = sentence.split()
    count = {}
    
    for word in words:
        if word in count:
            count[word]+=1
        else:
            count[word] = 1
    return count

def main() :
    sentence = (input("Enter the sentence :"))
    result =word_count(sentence)
    print (result)
    
main()