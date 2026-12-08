class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Employee(Person):
    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)

        self.emp_id = emp_id
        self.salary = salary


class Manager(Employee):
    def __init__(self, name, age, emp_id, salary,
                 department, designation):

        super().__init__(name, age, emp_id, salary)

        self.department = department
        self.designation = designation

    def display(self):
        print("\nManager Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)
        print("Department:", self.department)
        print("Designation:", self.designation)


m = Manager("Rahul", 30, 101, 50000,
            "IT", "Project Manager")

m.display()