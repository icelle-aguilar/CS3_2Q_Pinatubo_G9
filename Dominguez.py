# Dominguez, Andrea Francine D.

class ExpenseTracker:
    def  __init__(self):
        self.expenses = []
    def add(self, expense):
        self.expenses.append(expense)
        
    def getIt(self, name):
        for expense in self.expenses:
            if expense.name.lower() == name.lower():
                return expense
        return None
    def grabAll(self): 
        return self.expenses
    def removeIt(self, name):
        expense = self.getIt(name)
        if expense:
            self.expenses.remove(expense)
            return True
        return False
    def count(self):
        return len(self.expenses)
