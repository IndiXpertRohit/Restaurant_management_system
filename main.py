
from authentication.auth import signup, login
from menu.menu import menu_management
from orders.orders import customer_order
from billing.billing import generate_bill
from booking.booking import booking_management
from inventory.inventory import inventory_management

print("===================================")
print("   RESTAURANT MANAGEMENT SYSTEM")
print("===================================")

while True:

    print("\n1. Admin Signup")
    print("2. Admin Login")
    print("3. Customer Order")
    print("4. Generate Bill")
    print("5. Table Booking")
    print("6. Inventory Management")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        signup()

    elif choice == "2":
        if login():
            print("\nAdmin Dashboard Opened!")
            menu_management()

    elif choice == "3":
        customer_order()

    elif choice == "4":
        generate_bill()

    elif choice == "5":
        booking_management()

    elif choice == "6":
        inventory_management()

    elif choice == "7":
        print("Thank you for visiting!")
        break

    else:
        print("Invalid Choice!")
