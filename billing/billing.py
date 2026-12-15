
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent

ORDER_FILE = BASE_DIR / "data" / "orders.json"
BILL_FILE = BASE_DIR / "data" / "bills.json"


def load_orders():
    with open(ORDER_FILE, "r") as file:
        return json.load(file)


def save_bill(bill):
    with open(BILL_FILE, "w") as file:
        json.dump(bill, file, indent=4)


# Generate Bill
def generate_bill():

    print("\n===== RESTAURANT BILLING SYSTEM =====")

    orders = load_orders()

    if not orders:
        print("No Orders Available!")
        return

    try:
        order_id = int(input("Enter Order ID: "))
    except ValueError:
        print("Invalid Order ID!")
        return

    selected_order = None

    for order in orders:
        if order["order_id"] == order_id:
            selected_order = order
            break

    if selected_order is None:
        print("Order Not Found!")
        return

    if selected_order["status"] == "Paid":
        print("This Order Has Already Been Paid!")
        return

    print("\n========== CUSTOMER BILL ==========")

    print("Order ID:", selected_order["order_id"])
    print("Date:", selected_order["date"])

    print("-----------------------------------")

    for item in selected_order["items"]:

        print(
            item["food_name"],
            "x",
            item["quantity"],
            "=",
            item["total"]
        )

    print("-----------------------------------")

    subtotal = selected_order["subtotal"]

    gst_rate = 5
    discount_rate = 10

    gst = subtotal * gst_rate / 100

    discount = subtotal * discount_rate / 100

    final_amount = subtotal + gst - discount

    print("Subtotal: Rs.", round(subtotal, 2))
    print("GST (5%): Rs.", round(gst, 2))
    print("Discount (10%): Rs.", round(discount, 2))

    print("-----------------------------------")

    print("Final Amount: Rs.", round(final_amount, 2))

    print("===================================")

    confirm = input("Confirm Payment? (yes/no): ").lower()

    if confirm == "yes":

        selected_order["status"] = "Paid"

        selected_order["bill"] = {
            "subtotal": round(subtotal, 2),
            "gst": round(gst, 2),
            "discount": round(discount, 2),
            "final_amount": round(final_amount, 2),
            "payment_date": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

        with open(ORDER_FILE, "w") as file:
            json.dump(orders, file, indent=4)

        print("\nPayment Successful!")
        print("Thank You! Visit Again.")

    else:
        print("Payment Cancelled!")
