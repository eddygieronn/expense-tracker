# Expense Tracker - Installment 6: every job a function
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
    print("Made by: Eddy Gieronn Ugali  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax amount for a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message describing how big an expense is."""
    # ASSUMPTION: thresholds - replace with the ones from your Lab 5
    if amount < 50:
        return "Small expense."
    elif amount < 500:
        return "Medium expense."
    else:
        return "Big expense!"


def add_expense(expenses):
    """Ask for one expense and append it to the given list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(" ", size_message(amount))


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    for number, expense in enumerate(expenses, start=1):
        print(f"  {number}. {expense['item']} ({expense['category']}):"
              f"      ${expense['amount']}")


def show_total(expenses, tax_percent, budget):
    """Print the count, subtotal, tax, total and budget verdict."""
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    print(f"Expenses: {len(expenses)}")
    print(f"Subtotal: ${subtotal}")
    print(f"Tax ({tax_percent}%): ${tax}")
    print(f"Total: ${total}")
    if total > budget:
        print("Over budget!")
    else:
        print("Within budget.")


def main():
    """Run the whole tracker."""
    expenses = []

    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")
    while True:
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            break
        else:
            print("Please choose 1-4.")
    print_footer(name)


main()