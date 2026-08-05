names = ["lenin", "arun", "kumar", "lenin","arun", "suresh", "kumar", "lenin", "arun", "kumar"]

length_names = len(names)
print(length_names)

def remove_duplicates():
    unique_names = []
    for name in names:
        print("\n")
        print("Unique names:", unique_names)
        if name not in unique_names:
            unique_names.append(name)
        else:
            print(f"The name {name} is already in the list")
    print("\n")
    print(unique_names)

remove_duplicates()


def remove_duplicates_using_set():
    unique_names = set(names)
    print(unique_names)


remove_duplicates_using_set()