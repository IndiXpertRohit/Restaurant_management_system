
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent

MENU_FILE = BASE_DIR / "data" / "menu.json"
ORDER_FILE = BASE_DIR / "data" / "orders.json"


def load_data(file_path):
    with open(file_path, "r") as file:
        return json.load(file)


def save_data(file_path, data):
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


# Customer Order
def customer_order():

    print("\n===== CUSTOMER ORDER SYSTEM =====")

    menu = load_data(MENU_FILE)

    if not menu:
        print("Food Menu is Empty!")
        return

    order_items = []

    while True:

        print("\n===== AVAILABLE FOOD MENU =====")

        for item in menu:
            print(
                f'ID: {item["id"]} | '
                f'{item["name"]} | '
                f'Rs. {item["price"]}'
            )

        print("\n1. Add Food")
        print("2. Confirm Order")
        print("3. Cancel Order")

        choice = input("Enter Choice: ")

        if choice == "1":

            try:
                food_id = int(input("Enter Food ID: "))
                quantity = int(input("Enter Quantity: "))

                if quantity <= 0:
                    print("Quantity must be greater than zero!")
                    continue

            except ValueError:
                print("Please enter valid numbers!")
                continue

            food_found = False

            for food in menu:

                if food["id"] == food_id:

                    food_found = True

                    order_items.append({
                        "food_id": food["id"],
                        "food_name": food["name"],
                        "price": food["price"],
                        "quantity": quantity,
                        "total": food["price"] * quantity
                    })

                    print("Food Added to Order!")
                    break

            if not food_found:
                print("Invalid Food ID!")

        elif choice == "2":

            if not order_items:
                print("Please Add Food First!")
                continue

            subtotal = sum(
                item["total"] for item in order_items
            )

            orders = load_data(ORDER_FILE)

            order_id = max(
                [o["order_id"] for o in orders],
                default=0
            ) + 1

            new_order = {
                "order_id": order_id,
                "date": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "items": order_items,
                "subtotal": subtotal,
                "status": "Pending"
            }

            orders.append(new_order)

            save_data(ORDER_FILE, orders)

            print("\n===== ORDER CONFIRMED =====")
            print("Order ID:", order_id)

            for item in order_items:
                print(
                    item["food_name"],
                    "x",
                    item["quantity"],
                    "=",
                    item["total"]
                )

            print("Subtotal: Rs.", subtotal)
            print("Order Saved Successfully!")
            return

        elif choice == "3":

            print("Order Cancelled!")
            return

        else:
            print("Invalid Choice!")
