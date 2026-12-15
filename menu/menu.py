
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MENU_FILE = BASE_DIR / "data" / "menu.json"


# Read Menu Data
def load_menu():
    with open(MENU_FILE, "r") as file:
        return json.load(file)


# Save Menu Data
def save_menu(menu):
    with open(MENU_FILE, "w") as file:
        json.dump(menu, file, indent=4)


# Add Food Item
def add_food():

    print("\n===== ADD FOOD ITEM =====")

    menu = load_menu()

    name = input("Enter Food Name: ")

    try:
        price = float(input("Enter Food Price: "))

        if price <= 0:
            print("Price must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid price!")
        return

    new_id = max(
        [item["id"] for item in menu],
        default=0
    ) + 1

    food = {
        "id": new_id,
        "name": name,
        "price": price
    }

    menu.append(food)
    save_menu(menu)

    print("Food Item Added Successfully!")


# View Food Menu
def view_menu():

    print("\n===== FOOD MENU =====")

    menu = load_menu()

    if not menu:
        print("No Food Items Available!")
        return

    print("-" * 40)

    for item in menu:
        print("ID:", item["id"])
        print("Food:", item["name"])
        print("Price: Rs.", item["price"])
        print("-" * 40)


# Update Food Item
def update_food():

    print("\n===== UPDATE FOOD ITEM =====")

    menu = load_menu()

    try:
        food_id = int(input("Enter Food ID: "))
    except ValueError:
        print("Invalid Food ID!")
        return

    for item in menu:

        if item["id"] == food_id:

            name = input("Enter New Food Name: ")
            price = input("Enter New Price: ")

            if name.strip():
                item["name"] = name

            if price.strip():
                try:
                    new_price = float(price)

                    if new_price <= 0:
                        print("Price must be greater than zero!")
                        return

                    item["price"] = new_price

                except ValueError:
                    print("Invalid Price!")
                    return

            save_menu(menu)

            print("Food Updated Successfully!")
            return

    print("Food ID Not Found!")


# Delete Food Item
def delete_food():

    print("\n===== DELETE FOOD ITEM =====")

    menu = load_menu()

    try:
        food_id = int(input("Enter Food ID: "))
    except ValueError:
        print("Invalid Food ID!")
        return

    for item in menu:

        if item["id"] == food_id:

            menu.remove(item)
            save_menu(menu)

            print("Food Deleted Successfully!")
            return

    print("Food ID Not Found!")


# Menu Management
def menu_management():

    while True:

        print("\n===== MENU MANAGEMENT =====")

        print("1. Add Food Item")
        print("2. View Food Menu")
        print("3. Update Food Item")
        print("4. Delete Food Item")
        print("5. Back")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_food()

        elif choice == "2":
            view_menu()

        elif choice == "3":
            update_food()

        elif choice == "4":
            delete_food()

        elif choice == "5":
            break

        else:
            print("Invalid Choice!")
