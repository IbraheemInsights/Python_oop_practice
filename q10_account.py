class Account:
    def __init__(self, balance):
        self.__balance = balance  # private variable
    
    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited: {amount}, New Balance: {self.__balance}")
    
    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print(f"Withdrawn: {amount}, Remaining Balance: {self.__balance}")

a1 = Account(5000)
a1.deposit(1000)
a1.withdraw(2000)