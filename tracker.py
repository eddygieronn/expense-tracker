# Expense Tracker - Installment 7: remembers and never crashes
# Author: Eddy Gieronn Ugali


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("           EXPENSE TRACKER")
    print("     Know where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Print the goodbye line and the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Eddy Gieronn Ugali  |  Installment 7")
    print("=" * 40)


def ask_number(prompt):
    """Ask until the user types a number; return it as a float."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message describing how big an expense is."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def load_expenses():
    """Read expenses.csv and return the list of expense records."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                try:
                    expenses.append({
                        "item": parts[0],
                        "amount": float(parts[1]),
                        "category": parts[2],
                    })
                except (ValueError, IndexError):
                    continue  # skip a damaged line instead of crashing
    except FileNotFoundError:
        print("No saved expenses yet.")
        return expenses
    print(f"Loaded {len(expenses)} saved expenses.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with every expense in the list."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},"
                       f"{expense['category']}\n")


def add_expense(expenses):
    """Ask for one expense, append it to the list and save the file."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    print(" ", size_message(amount))
    save_expenses(expenses)


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    for number, expense in enumerate(expenses, start=1):
        print(f"  {number}. {expense['item']} ({expense['category']}):"
              f"\t${expense['amount']:.2f}")


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and the budget verdict."""
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    print(f"  {'Expenses:':<13}{len(expenses)}")
    print(f"  {'Subtotal:':<13}${subtotal:.2f}")
    print(f"  {f'Tax ({tax_percent}%):':<13}${tax:.2f}")
    print(f"  {'Grand total:':<13}${total:.2f}")
    if total > budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${budget - total:.2f} left.")
    else:
        print(f"  Within budget. ${budget - total:.2f} left.")


def main():
    """Run the whole tracker."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")
    print_footer(name)


main()