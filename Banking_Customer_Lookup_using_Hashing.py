def display_menu():
    print("\nBanking Customer Lookup Using Hashing")
    print("1. Insert customer record")
    print("2. Search customer record")
    print("3. Update customer record")
    print("4. Delete customer record")
    print("5. Display all customer records")
    print("6. Exit")


def insert_customer(records):
    try:
        account_number = int(input("Enter account number: ").strip())
    except ValueError:
        print("Invalid account number. Please enter an integer.")
        return

    if account_number in records:
        print(f"Account number {account_number} already exists.")
        return

    customer_name = input("Enter customer name: ").strip()
    if not customer_name:
        print("Customer name cannot be empty.")
        return

    records[account_number] = customer_name
    print(f"Inserted record: {account_number} -> {customer_name}")


def search_customer(records):
    try:
        account_number = int(input("Enter account number to search: ").strip())
    except ValueError:
        print("Invalid account number. Please enter an integer.")
        return

    customer_name = records.get(account_number)
    if customer_name is not None:
        print(f"Found: {account_number} -> {customer_name}")
    else:
        print(f"Account number {account_number} not found.")


def update_customer(records):
    try:
        account_number = int(input("Enter account number to update: ").strip())
    except ValueError:
        print("Invalid account number. Please enter an integer.")
        return

    if account_number not in records:
        print(f"Account number {account_number} does not exist.")
        return

    customer_name = input("Enter new customer name: ").strip()
    if not customer_name:
        print("Customer name cannot be empty.")
        return

    records[account_number] = customer_name
    print(f"Updated record: {account_number} -> {customer_name}")


def delete_customer(records):
    try:
        account_number = int(input("Enter account number to delete: ").strip())
    except ValueError:
        print("Invalid account number. Please enter an integer.")
        return

    if account_number in records:
        del records[account_number]
        print(f"Deleted record for account number {account_number}.")
    else:
        print(f"Account number {account_number} not found.")


def display_all_customers(records):
    if not records:
        print("No customer records available.")
        return

    print("\nAll customer records:")
    for account_number, customer_name in sorted(records.items()):
        print(f"Account: {account_number}, Name: {customer_name}")


def main():
    records = {}

    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            insert_customer(records)
        elif choice == "2":
            search_customer(records)
        elif choice == "3":
            update_customer(records)
        elif choice == "4":
            delete_customer(records)
        elif choice == "5":
            display_all_customers(records)
        elif choice == "6":
            print("Exiting banking customer lookup.")
            break
        else:
            print("Invalid choice. Please select a number between 1 and 6.")


if __name__ == "__main__":
    main()
