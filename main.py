import json
from product import product

def display_product(inventory):
    print("-----------------------------------------------------------------------------")
    print("All Products")
    for item in inventory:
        item.display_info()


def add_product(latest_id, inventory):
    while True:
        try:
            id = latest_id
            name = str(input("Name: "))
            price = float(input("Price: "))
            stock = int(input("Stock: "))
            Product = product(id, name, price, stock)
            inventory.append(Product)
            print("Product added successfully!")
            break
        except ValueError:
            print("invalid input, stock must be number!")


def load_id(inventory):
    if len(inventory) <= 0:
        return 1001
    elif len(inventory) > 0:
        id = []
        for item in inventory:
            id.append(item.get_id())
        return max(id) + 1


def load_file(FILE_NAME):
    try:
        print("file loading...")
        with open(FILE_NAME, 'r') as file:
            data = json.load(file)
            inventory = []
            for item in data:
                Product = product(item["id"], item["name"], item["price"], item["stock"])
                inventory.append(Product)

            print("File loaded successfully!")
            return inventory

        
    except json.JSONDecodeError:
        print("invalid file!")
        return []


def update_stock(inventory):
         while True:
            try:
                if len(inventory) >= 0:

                    id = int(input("ID:"))
                    for item in inventory:
                        if item.get_id() == id:
                            print("--------------------------------------------------------------------------")
                            print("Product Found")
                            item.display_info()
                            newstock = int(input("Stock: "))
                            item.update_stock(newstock)
                            print("Stock updated Successfully!")
                    break
                else:
                    print("inventory is empty!")
                    break
            
            except ValueError:
                print("invalid input! try agn.")


def search_product(inventory):
         while True:
            try:
                if len(inventory) >= 0:
                    id = int(input("ID:"))
                    for item in inventory:
                        if item.get_id() == id:
                            print("-----------------------------------------------------------------------------")
                            print("Product Found")
                            item.display_info()
                    break

                else:
                    print("inventory is empty!")
                    break
            
            except ValueError:
                print("invalid input! try agn.")


def save_inventory(FILE_NAME, inventory):
    data = []
    for item in inventory:
        data.append(item.todict())
    with open (FILE_NAME, 'w') as file:
        json.dump(data, file, indent=4)
        print("Inventory saved successfully!")


def quit(FILE_NAME, inventory):
    save_inventory(FILE_NAME, inventory)
    print("\n")
    print("Thank you for using Inventory Management System.")
    print("Program terminated.")


def mainmenu():
    print("-------------MENU-------------")
    print("1. Display all Product")
    print("2. Add Product")
    print("3. Update Stock")
    print("4. Search Product")
    print("5. Save Inventory")
    print("6. Quit")


def main():
    print("==============================================================================")
    print("INVENTORY MANAGEMENT SYSTEN")
    print("==============================================================================")
    FILE_NAME = "inventory.json"
    inventory = []
    inventory = load_file(FILE_NAME)
    mainmenu()

    while True:
        latest_id = load_id(inventory)
        try:
            print("-----------------------------------------------------------------------------")
            choice = int(input("choice:"))
            if choice == 1:
                display_product(inventory)
            elif choice == 2:
                add_product(latest_id, inventory)
            elif choice == 3:
                update_stock(inventory)
            elif choice == 4:
                search_product(inventory)
            elif choice == 5:
                save_inventory(FILE_NAME, inventory)
            elif choice == 6:
                quit(FILE_NAME, inventory)
                break
        except ValueError:
            print("invalid input! try agn.")


main()