inventory={}

def add_stock(stock,quantity):
    if stock in inventory:
            inventory[stock] += quantity
    else:
        inventory[stock] = quantity
        print("stock added")

def remove_stock(stock,quantity):
    if stock not in inventory:
            print("no stock")
    elif quantity> inventory[stock]:
        print("not available")
    else :
        inventory[stock] -= quantity 
        print("stock removed")

def view_stock():
    if len(inventory) == 0:
            print("no stock")
    else:
        print(inventory)


def inventory_system(choice,stock,quantity):
    if choice == 1:
       add_stock(inventory,stock,quantity)
    elif choice == 2:
        remove_stock(inventory,stock,quantity)
    elif choice == 3:
        view_stock(inventory,stock,quantity)
    else:
        print("invalid choice")

def main():
    while True:
        print("1. Add stock")
        print("2. Remove stock")
        print("3. View Inventory")
        print("4. Exit")
        choice=int(input("Enter your choice: "))
        if choice == 4:
            break
        else:
            if choice != 3:
                stock=input("Enter the stock: ")
                quantity=int(input("Enter the quantity: "))
            inventory_system(choice,stock,quantity)
main()
