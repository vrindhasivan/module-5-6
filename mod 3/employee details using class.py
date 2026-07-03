class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def display(self):
        print("employee name:", self.name)
        print("salary:", self.salary)
e = Employee("Rahul", 50000)
e.display()