#Trisha Mayelle Z. Fos
class Expense:
    def __init__(self, name, amount, category, date, payment_method):
        self.name = name
        self.amount = amount
        self.category = category
        self.date = date
        self.payment_method = payment_method

    def __str__(self):
        return f"{self.name} - ₱{self.amount:.2f} - {self.category}"
