# Expense Tracker Task
# Implemented task from ruige branch

class ExpenseTracker:
    def __init__(self):
        self.expenses = []
    
    def add_expense(self, amount):
        self.expenses.append(amount)
    
    def get_expenses(self):
        return self.expenses
