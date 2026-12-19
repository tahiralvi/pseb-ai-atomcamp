# Q6: Control flow

orders = [101, 102, 103]

while True:
    print("\n--- Order Menu ---")
    print("Type 'search' to find an order ID")
    print("Type 'status' to check an order status")
    print("Type 'exit' to quit")

    choice = input("Your choice: ").strip().lower()

    if choice == "exit":
        print("Goodbye!")
        break

    elif choice == "search":
        try:
            order_id = int(input("Enter order ID to search: "))
        except ValueError:
            print("Please enter a valid numeric order ID.")
            continue

        for oid in orders:
            if oid == order_id:
                print(f"Order {order_id} found.")
                break
        else:
            print("Not found")

    elif choice == "status":
        status = input("Enter status (pending/shipped/cancelled): ").strip().lower()

        match status:
            case "pending":
                print("Your order is being prepared.")
            case "shipped":
                print("Your order is on the way.")
            case "cancelled":
                print("Your order has been cancelled.")
            case _:
                print("Unknown status.")

    else:
        print("Invalid option. Try again.")