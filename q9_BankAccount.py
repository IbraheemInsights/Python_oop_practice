class BankAccount:
    def withdraw(self, balance, amount):
        if amount > balance:
            print("Insufficient balance")
        else:
            balance -= amount
            print(f"Withdrawn: {amount}, Remaining balance: {balance}")

class SavingsAccount(BankAccount):
    minimum_balance = 1000
    
    def withdraw(self, balance, amount):
        if balance - amount < self.minimum_balance:
            print(f"Cannot withdraw! Minimum balance of {self.minimum_balance} must be maintained")
        else:
            balance -= amount
            print(f"Withdrawn: {amount}, Remaining balance: {balance}")

s1 = SavingsAccount()
s1.withdraw(5000, 4500)
s1.withdraw(5000, 500)