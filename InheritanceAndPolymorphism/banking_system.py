class Account:
    """Base bank account class."""

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance.")


class SavingsAccount(Account):
    """Savings account adds interest calculation."""

    def __init__(self, owner, balance, interest_rate=0.05):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        self.balance += self.balance * self.interest_rate


if __name__ == "__main__":
    savings = SavingsAccount("Alex", 10000)
    savings.deposit(5000)
    savings.add_interest()

    print(savings.balance)
