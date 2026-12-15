
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INVENTORY_FILE = BASE_DIR / "data" / "inventory.json"


# Load Inventory
def load_inventory():

    with open(INVENTORY_FILE, "r") as file:
        return json.load(file)


# Save Inventory
def save_inventory(inventory):

    with open(INVENTORY_FILE, "w") as file:
        json.dump(inventory, file, indent=4)


# Add Inventory Item
def add_item():

    print("\n===== ADD INVENTORY ITEM =====")

    inventory = load_inventory()

    name = input("Enter Item Name: ").strip()

    if not name:
        print("Item Name Cannot Be Empty!")
        return

    for item in inventory:
        if item["name"].lower() == name.lower():
            print("Item Already Exists!")
            return

    try:
        quantity = float(input("Enter Quantity: "))

        if quantity < 0:
            print("Quantity Cannot Be Negative!")
            return

    except ValueError:
        print("Invalid Quantity!")
        return

    unit = input("Enter Unit (kg/litre/pcs): ").strip()

    if not unit:
        print("Unit is Required!")
        return

    new_id = max(
        [item["id"] for item in inventory],
        default=0
    ) + 1

    new_item = {
        "id": new_id,
        "name": name,
        "quantity": quantity,
        "unit": unit
    }

    inventory.append(new_item)

    save_inventory(inventory)

    print("Inventory Item Added Successfully!")


# View Inventory
def view_inventory():

    print("\n===== RESTAURANT INVENTORY =====")

    inventory = load_inventory()

    if not inventory:
        print("Inventory Is Empty!")
        return

    for item in inventory:

        print("------------------------------")
        print("ID:", item["id"])
        print("Name:", item["name"])
        print("Quantity:", item["quantity"], item["unit"])


# Update Stock
def update_stock():

    print("\n===== UPDATE STOCK =====")

    inventory = load_inventory()

    try:
        item_id = int(input("Enter Item ID: "))
        quantity = float(input("Enter New Quantity: "))

        if quantity < 0:
            print("Quantity Cannot Be Negative!")
            return

    except ValueError:
        print("Invalid Input!")
        return

    for item in inventory:

        if item["id"] == item_id:

            item["quantity"] = quantity

            save_inventory(inventory)

            print("Stock Updated Successfully!")
            return

    print("Item Not Found!")


# Delete Inventory Item
def delete_item():

    print("\n===== DELETE INVENTORY ITEM =====")

    inventory = load_inventory()

    try:
        item_id = int(input("Enter Item ID: "))
    except ValueError:
        print("Invalid Item ID!")
        return

    for item in inventory:

        if item["id"] == item_id:

            inventory.remove(item)

            save_inventory(inventory)

            print("Item Deleted Successfully!")
            return

    print("Item Not Found!")


# Low Stock Alert
def low_stock():

    print("\n===== LOW STOCK ALERT =====")

    inventory = load_inventory()

    found = False

    for item in inventory:

        if item["quantity"] <= 5:

            print(
                item["name"],
                "-",
                item["quantity"],
                item["unit"],
                "(LOW STOCK)"
            )

            found = True

    if not found:
        print("All Items Have Sufficient Stock!")


# Inventory Management Menu
def inventory_management():

    while True:

        print("\n===== INVENTORY MANAGEMENT =====")

        print("1. Add Inventory Item")
        print("2. View Inventory")
        print("3. Update Stock")
        print("4. Delete Item")
        print("5. Low Stock Alert")
        print("6. Back")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_item()

        elif choice == "2":
            view_inventory()

        elif choice == "3":
            update_stock()

        elif choice == "4":
            delete_item()

        elif choice == "5":
            low_stock()

        elif choice == "6":
            break

        else:
            print("Invalid Choice!")
