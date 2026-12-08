class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name


class Developer(Employee):
    def __init__(self, emp_id, name, language):
        super().__init__(emp_id, name)
        self.language = language

    def display(self):
        print("\nDeveloper Details")
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Programming Language:", self.language)


class Tester(Employee):
    def __init__(self, emp_id, name, tool):
        super().__init__(emp_id, name)
        self.tool = tool

    def display(self):
        print("\nTester Details")
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Testing Tool:", self.tool)


d = Developer(101, "Amit", "Python")
t = Tester(102, "Raj", "Selenium")

d.display()
t.display()