# Create an expense tracker based on the price and category of the item

class Expenses:
    def __init__(self, name, category, amount):
        self.name = name
        self.category = category
        self.amount = amount

    def __str__(self):
        return f"{self.name} | {self.category} | GHC{self.amount: .2f}"
    

expenses = []
    

def add_expense():
    name = input("Enter the name of the product: ")
    category = input("Enter the category of this product:  ")
    amount = float(input("Enter the price of the product: "))

    expense = Expenses(name, category, amount)
    expenses.append(expense)


    print("Expense added")



def view_expenditure():
    if not expenses:
        print("No expense detail found")
        return
    for expense in expenses:
        print(expense)


def show_total():
    amounts = list(map(lambda expense: expense.amount, expenses))
    total = sum(amounts)

    print(f"Total spent: GHC{total: .2f}")


def show_category_total():
    category = input("Enter the category you want to view total for: ")
    category_expenses = list(filter(lambda expense: expense.category.lower() == category.lower(), expenses))
    if not category_expenses:
        print(f"No expenses found for category '{category}'")
        return
    total = sum(expense.amount for expense in category_expenses)
    print(f"Total spent on {category}: GHC{total: .2f}")

def high_expenses():
    threshold = float(input("Enter the amount threshold to view high expenses: "))
    high_expenses = list(filter(lambda expense: expense.amount > threshold, expenses))
    if not high_expenses:
        print(f"No expenses found above GHC{threshold: .2f}")
        return
    print(f"Expenses above GHC{threshold: .2f}:")
    for expense in high_expenses:
        print(expense)  

def main():
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenditure")
        print("3. Show Total Expenditure")
        print("4. Show Total by Category")
        print("5. Show High Expenses")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenditure()
        elif choice == '3':
            show_total()
        elif choice == '4':
            show_category_total()
        elif choice == '5':
            high_expenses()
        elif choice == '6':
            print("Exiting the expense tracker.")
            break
        else:
            print("Invalid choice. Please try again.")  

if __name__ == "__main__":
    main()




    

