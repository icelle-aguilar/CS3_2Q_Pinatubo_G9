#Icelle Samantha H. Aguilar
from Dominguez import ExpenseTracker
from Fos import Expense

tracker=ExpenseTracker()

while True:
    print(f"\n--- EXPENSE TRACKER ---\nWould you want to...")
    print(f" a. add an expense\n b. find an expense\n c. view all expenses")
    print(f" d. remove an expense\n e. count all expenses\n f. exit the program")
    
    choice=input(f"Enter your choice (a/b/c/d/e/f): ")

#ADD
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

#FIND
    elif choice.startswith("b"):
        print(f"\n--- FIND AN EXPENSE ---")

        if tracker.count()==0:
            print(f"You need to add an expense first!")
        else: 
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

    #LIST
    elif choice.startswith("c"):
        print(f"\n--- EXPENSES LIST ---")

        if tracker.count()==0:
            print(f"You need to add an expense first!")
        else: 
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

#REMOVE
    elif choice.startswith("d"):
        print(f"\n--- REMOVE AN EXPENSE ---")
        if tracker.count()==0:
            print(f"You need to add an expense first!")
        else: 
            name = input(f"Enter expense name to remove: ")

            if tracker.removeIt(name):
                print(f"Expense removed successfully!")
            else:
                print(f"Expense not found.")

#COUNT
    elif choice.startswith("e"):
        print(f"\n--- EXPENSES COUNT ---")
        print(f"Total number of expenses: {tracker.count()}")

#EXIT
    elif choice.startswith("f"):
        print(f"\n--- EXIT PROGRAM ---")
        print(f"Thank you for using our program!")
        break

    else:
        print(f"Invalid choice. Please try again.")
