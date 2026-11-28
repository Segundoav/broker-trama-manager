from datetime import datetime

import database
from excel_handler import read_workers, check_workers


def ask_date(message):
    """Ask the user for a date in dd/mm/yyyy format. Return the text, or None if it is invalid."""
    text = input(message)
    try:
        datetime.strptime(text, "%d/%m/%Y")
        return text
    except ValueError:
        print("Invalid date. Use dd/mm/yyyy.")
        return None


def save_customer(dni, official):
    """Save a customer in the database using the official name from the API."""
    database.insert_customer(
        dni,
        official["first_names"],
        official["paternal_surname"],
        official["maternal_surname"],
    )


def check_file():
    """Menu option 1: read an Excel file, check each DNI and name with the API, and save the customers."""
    name = input("Excel file name (with .xls): ")
    try:
        workers = read_workers(name)
    except FileNotFoundError:
        print("File not found.")
        return
    results = check_workers(workers)
    for result in results:
        worker = result["worker"]
        if result["status"] == "OK":
            save_customer(worker["dni"], result["official"])
        elif result["status"] == "DIFFERENT":
            official = result["official"]
            print("\nDNI", worker["dni"])
            print("  Excel   :", worker["first_names"], worker["paternal_surname"], worker["maternal_surname"])
            print("  Official:", official["first_names"], official["paternal_surname"], official["maternal_surname"])
            if input("  Use the official name? (y/n): ").lower() == "y":
                save_customer(worker["dni"], official)
        else:
            print("\nDNI", worker["dni"], "was not found in the API.")
    print("\nDone.")


def find_customer():
    """Menu option 2: ask for a DNI and show the customer."""
    dni = input("DNI: ")
    print(database.find_customer(dni) or "Customer not found.")


def set_birth_date():
    """Menu option 3: ask for a DNI and a birth date, and save the date."""
    dni = input("DNI: ")
    date = ask_date("Birth date (dd/mm/yyyy): ")
    if date and database.update_birth_date(dni, date):
        print("Birth date saved.")
    elif date:
        print("Customer not found.")


def delete_customer():
    """Menu option 4: ask for a DNI and delete that customer."""
    dni = input("DNI: ")
    print("Deleted." if database.delete_customer(dni) else "Customer not found.")


def add_policy():
    """Menu option 5: add a policy to an existing customer."""
    dni = input("Customer DNI: ")
    if not database.find_customer(dni):
        print("Customer not found.")
        return
    number = input("Policy number: ")
    date = ask_date("Start date (dd/mm/yyyy): ")
    if date:
        database.insert_policy(dni, number, date)
        print("Policy saved.")


def show_policies():
    """Menu option 6: show all policies with their customer (uses a SQL JOIN)."""
    for row in database.list_policies_with_customer():
        print(row)


def main():
    """Create the tables and run the menu until the user chooses 0."""
    database.create_tables()
    options = {
        "1": check_file,
        "2": find_customer,
        "3": set_birth_date,
        "4": delete_customer,
        "5": add_policy,
        "6": show_policies,
    }
    while True:
        print("\n1. Check an Excel file")
        print("2. Find a customer")
        print("3. Set a birth date")
        print("4. Delete a customer")
        print("5. Add a policy")
        print("6. Show policies with customer")
        print("0. Exit")
        choice = input("Option: ")
        if choice == "0":
            break
        action = options.get(choice)
        if action:
            action()
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()