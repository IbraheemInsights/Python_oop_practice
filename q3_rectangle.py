class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def area(self):
        print(f"Area: {self.length * self.width}")

r1 = Rectangle(10, 5)
r1.area()