class ExpenseTracker:
    """Store expenses and calculate the total."""

    def __init__(self):
        self.expenses = []

    def add_expense(self, amount):
        self.expenses.append(amount)

    def total_expense(self):
        return sum(self.expenses)


if __name__ == "__main__":
    expense_tracker = ExpenseTracker()
    expense_tracker.add_expense(200)
    expense_tracker.add_expense(300)

    print(expense_tracker.total_expense())
