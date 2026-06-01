class InsufficientBalanceError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError("Error: Insufficient balance!")
    else:
        print(f"Withdrawn: {amount}, Remaining Balance: {balance - amount}")

try:
    withdraw(5000, 6000)
except InsufficientBalanceError as e:
    print(e)