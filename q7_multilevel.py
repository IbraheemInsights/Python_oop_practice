class Person:
    def __init__(self, name):
        self.name = name
    
    def display(self):
        print(f"Name: {self.name}")

class Employee(Person):
    def __init__(self, name, company):
        super().__init__(name)
        self.company = company
    
    def display(self):
        super().display()
        print(f"Company: {self.company}")

class Manager(Employee):
    def __init__(self, name, company, department):
        super().__init__(name, company)
        self.department = department
    
    def display(self):
        super().display()
        print(f"Department: {self.department}")

m1 = Manager("Ibraheem", "Adobe", "AI")
m1.display()