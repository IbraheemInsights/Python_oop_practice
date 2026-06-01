class Circle:
    def area(self, radius):
        print(f"Circle Area: {3.14 * radius * radius}")

class Square:
    def area(self, side):
        print(f"Square Area: {side * side}")

shapes = [Circle(), Square()]

for shape in shapes:
    if isinstance(shape, Circle):
        shape.area(10)
    else:
        shape.area(5)