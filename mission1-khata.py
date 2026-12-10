
def add_due(khata, name, amount):
    if amount <= 0:
        return "টাকার পরিমাণ ০-এর বেশি হতে হবে"

    if name in khata:
        khata[name] += amount
    else:
        khata[name] = amount

    return "Due added successfully"


def pay(khata, name, amount=None):
    if name not in khata:
        return None

    due = khata[name]

    if amount is None:
        amount = due

    if amount <= 0:
        return "টাকার পরিমাণ ০-এর বেশি হতে হবে"

    if amount < due:
        remaining = due - amount
        khata[name] = remaining
        return (0, remaining)

    elif amount == due:
        del khata[name]
        return (0, 0)

    else:
        change = amount - due
        del khata[name]
        return (change, 0)


def total_due(khata):
    return sum(khata.values())


def top_debtor(khata):
    if not khata:
        return None

    top_name = None
    highest_due = 0

    for name, amount in khata.items():
        if amount > highest_due:
            highest_due = amount
            top_name = name

    return (top_name, highest_due)


def report(khata):
    print("\n-- CUSTOMER REPORT --")

    if not khata:
        print("No customer found.")
        return

    for name, amount in khata.items():
        print(f"Customer: {name} | Due: {amount} Tk")

    print("------------------")
    print(f"Total Customers: {len(khata)}")
    print(f"Total Due: {total_due(khata)} Tk")


def add_many(khata, *entries):
    for name, amount in entries:
        result = add_due(khata, name, amount)
        print(f"{name}: {result}")

khata = {}

while True:
    print("\n===== CUSTOMER DUE MANAGEMENT =====")
    print("1. Add Due")
    print("2. Pay Due")
    print("3. Total Due")
    print("4. Top Debtor")
    print("5. Full Report")
    print("6. Exit")

    choice = input("Select your choice: ")

    if choice == "1":
        name = input("Enter customer name: ")
        amount = int(input("Enter due amount: "))

        result = add_due(khata, name, amount)
        print(result)

    elif choice == "2":
        name = input("Enter customer name: ")

        payment = input(
            "Enter payment amount: "
        )

        if payment == "":
            result = pay(khata, name)
        else:
            result = pay(khata, name, int(payment))

        if result is None:
            print("Customer not found.")

        elif isinstance(result, str):
            print(result)

        else:
            change, remaining = result

            print(f"ফেরত: {change} টাকা")
            print(f"{name}-এর বাকি: {remaining} টাকা")

    elif choice == "3":
        total = total_due(khata)
        top = top_debtor(khata)

        print(f"মোট বাকি: ৳{total}")

        if top is None:
            print("কোনো Customer নেই।")
        else:
            print(f"সবচেয়ে বেশি বাকি: {top[0]} — ৳{top[1]}")

    elif choice == "4":
        result = top_debtor(khata)

        if result is None:
            print("No customer found.")
        else:
            print(f"Top Debtor: {result[0]}")
            print(f"Due Amount: {result[1]} Tk")

    elif choice == "5":
        report(khata)

    elif choice == "6":
        print("Application closed.")
        break

    else:
        print("Invalid choice!")
