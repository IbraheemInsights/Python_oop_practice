class Employee:
    company_name = "Amazon"
    
    def __init__(self, employee_name):
        self.employee_name = employee_name
    
    def display(self):
        print(f"Company: {Employee.company_name}, Employee: {self.employee_name}")

e1 = Employee("Ibraheem")
e1.display()