
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent

BOOKING_FILE = BASE_DIR / "data" / "bookings.json"

TOTAL_TABLES = 10


def load_bookings():
    with open(BOOKING_FILE, "r") as file:
        return json.load(file)


def save_bookings(bookings):
    with open(BOOKING_FILE, "w") as file:
        json.dump(bookings, file, indent=4)


# Book a Table
def book_table():

    print("\n===== TABLE BOOKING =====")

    bookings = load_bookings()

    name = input("Enter Customer Name: ")
    phone = input("Enter Phone Number: ")
    booking_date = input("Enter Date (YYYY-MM-DD): ")
    booking_time = input("Enter Time (HH:MM): ")

    try:
        guests = int(input("Enter Number of Guests: "))

        if guests <= 0:
            print("Guests must be greater than zero!")
            return

        date_time = datetime.strptime(
            booking_date + " " + booking_time,
            "%Y-%m-%d %H:%M"
        )

        if date_time < datetime.now():
            print("Please select a future date and time!")
            return

    except ValueError:
        print("Invalid Date, Time or Guest Count!")
        return

    if not name.strip() or not phone.strip():
        print("Name and phone are required!")
        return

    # Check existing bookings for same time
    booked_tables = []

    for booking in bookings:
        if (
            booking["date"] == booking_date
            and booking["time"] == booking_time
            and booking["status"] == "Booked"
        ):
            booked_tables.append(booking["table_number"])

    available_tables = [
        table for table in range(1, TOTAL_TABLES + 1)
        if table not in booked_tables
    ]

    if not available_tables:
        print("Sorry! No Tables Available.")
        return

    table_number = available_tables[0]

    booking_id = max(
        [b["booking_id"] for b in bookings],
        default=0
    ) + 1

    new_booking = {
        "booking_id": booking_id,
        "customer_name": name,
        "phone": phone,
        "date": booking_date,
        "time": booking_time,
        "guests": guests,
        "table_number": table_number,
        "status": "Booked"
    }

    bookings.append(new_booking)

    save_bookings(bookings)

    print("\nTable Booked Successfully!")
    print("Booking ID:", booking_id)
    print("Table Number:", table_number)


# View All Bookings
def view_bookings():

    print("\n===== ALL BOOKINGS =====")

    bookings = load_bookings()

    if not bookings:
        print("No Bookings Found!")
        return

    for booking in bookings:

        print("--------------------------------")
        print("Booking ID:", booking["booking_id"])
        print("Customer:", booking["customer_name"])
        print("Phone:", booking["phone"])
        print("Date:", booking["date"])
        print("Time:", booking["time"])
        print("Guests:", booking["guests"])
        print("Table:", booking["table_number"])
        print("Status:", booking["status"])


# Search Booking
def search_booking():

    print("\n===== SEARCH BOOKING =====")

    bookings = load_bookings()

    try:
        booking_id = int(input("Enter Booking ID: "))
    except ValueError:
        print("Invalid Booking ID!")
        return

    for booking in bookings:

        if booking["booking_id"] == booking_id:

            print("Customer:", booking["customer_name"])
            print("Phone:", booking["phone"])
            print("Date:", booking["date"])
            print("Time:", booking["time"])
            print("Table:", booking["table_number"])
            print("Status:", booking["status"])
            return

    print("Booking Not Found!")


# Cancel Booking
def cancel_booking():

    print("\n===== CANCEL BOOKING =====")

    bookings = load_bookings()

    try:
        booking_id = int(input("Enter Booking ID: "))
    except ValueError:
        print("Invalid Booking ID!")
        return

    for booking in bookings:

        if booking["booking_id"] == booking_id:

            if booking["status"] == "Cancelled":
                print("Booking Already Cancelled!")
                return

            booking["status"] = "Cancelled"

            save_bookings(bookings)

            print("Booking Cancelled Successfully!")
            return

    print("Booking Not Found!")


# Table Booking Menu
def booking_management():

    while True:

        print("\n===== TABLE BOOKING MANAGEMENT =====")

        print("1. Book a Table")
        print("2. View All Bookings")
        print("3. Search Booking")
        print("4. Cancel Booking")
        print("5. Back")

        choice = input("Enter Choice: ")

        if choice == "1":
            book_table()

        elif choice == "2":
            view_bookings()

        elif choice == "3":
            search_booking()

        elif choice == "4":
            cancel_booking()

        elif choice == "5":
            break

        else:
            print("Invalid Choice!")
