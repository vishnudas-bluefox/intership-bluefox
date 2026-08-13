"""
 Zero-based indexing
Print only the characters at even index positions in a given string.
Sample: Input: "pynative" → Output: p n t v
"""


def even_index(text):
    for i in range(0,len(text),2):
       print(f"index {i}: {text[i]}")
def main():
    text=input("Enter a string: ")
    even_index(text)
main()

