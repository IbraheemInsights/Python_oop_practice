class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
    
    def display(self):
        print(f"Brand: {self.brand}, Price: {self.price}")

l1 = Laptop("Dell", 55000)
l1.display()