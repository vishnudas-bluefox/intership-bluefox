string1 = "listen"

string2= "silent"




if len(string1) != len(string2):
    print("The strings are not anagrams.")
    exit()

char_count_string1 = {}

# char_count_string1 = {
#     "l":1,
#     "i":1,
#     "s":1,
#     "t":1,
#     "e":1,
#     "n":1,
# }

for char in string1:
    if char not in char_count_string1:
        char_count_string1[char] = 1
    else:
        char_count_string1[char] += 1


for char in string2:
    char_count_str2 = string2.count(char)
    if char_count_str2 != char_count_string1[char]:
        print("The strings are not anagrams.")
        break
else:
    print("The strings are anagrams.")