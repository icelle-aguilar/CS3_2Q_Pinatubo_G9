#Icelle Samantha H. Aguilar
from Dominguez import ExpenseTracker
from Fos import Expense

tracker=ExpenseTracker()

while True:
    print(f"--- EXPENSE TRACKER ---\nWould you want to...")
    print(f" a. add an expense\n b. find an expense\n c. view all expenses")
    print(f" d. remove an expense\n e. count all expenses\n f. exit the program")
    
    choice=input(f"Enter your choice: ")
    
    # 1. ADD EXPENSE
    if choice.startswith("a"):
        print(f"\n--- ADD AN EXPENSE ---")

        name = input(f"Expense name: ")
        amount = input(f"Amount: ₱")
        if amount.isdigit():
            amount=float(amount)
        else:
            print(f"Invalid amount!")
            continue

        category = input(f"Category: ")
        date = input(f"Date: ")
        payment_method = input(f"Payment method: ")

        expense = Expense(name, amount, category, date, payment_method)
        tracker.add(expense)

        print(f"Expense added successfully!")

    # 2. SEARCH EXPENSE
    if choice.startswith("b"):
        print("\n--- FIND AN EXPENSE ---")

        name = input(f"Enter expense name: ")
        expense = tracker.getIt(name)

        if expense:
            print(f"\nExpense found!")
            print(f"Name: {expense.name}")
            print(f"Amount: ₱{expense.amount:.2f}")
            print(f"Category: {expense.category}")
            print(f"Date: {expense.date}")
            print(f"Payment Method: {expense.payment_method}")
        else:
            print(f"Expense not found.")

    # 3. VIEW ALL EXPENSES
    if choice.startswith("c"):
        print(f"\n--- EXPENSES LIST ---")

        expenses = tracker.grabAll()

        if expenses:
            for expense in expenses:
                print(f"\nName: {expense.name}")
                print(f"Amount: ₱{expense.amount:.2f}")
                print(f"Category: {expense.category}")
                print(f"Date: {expense.date}")
                print(f"Payment Method: {expense.payment_method}")
        else:
            print(f"No expenses recorded.")

    # 4. REMOVE EXPENSE
    if choice.startswith("d"):
        print(f"\n--- REMOVE AN EXPENSE ---")

        name = input(f"Enter expense name to remove: ")

        if tracker.removeIt(name):
            print(f"Expense removed successfully!")
        else:
            print(f"Expense not found.")

    # 5. COUNT EXPENSES
    if choice.startswith("e"):
        print("\n--- EXPENSES COUNT ---")
        print(f"Total number of expenses: {tracker.count()}")

    # 6. EXIT
    if choice.startswith("f"):
        print(f"\n--- EXIT PROGRAM ---")
        print(f"Thank you for using our program!")
        break

    else:
        print(f"Invalid choice. Please try again.")
