class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_details(self):
        print(f"Employee Name: {self.name}")
        print(f"Salary: ${self.salary}")

# Manager class inherits from Employee
class Manager(Employee):
    def __init__(self, name, salary, department):
        # Call the parent constructor
        super().__init__(name, salary)
        self.department = department

    # Overriding the parent class method
    def show_details(self):
        # Extend the parent behavior
        super().show_details()
        print(f"Department: {self.department}")
        print("Role: Manager")

# Example usage
emp = Employee("Bhupal", 50000)
mgr = Manager("James", 85000, "IT")

print("=== Employee Details ===")
emp.show_details()

print("\n=== Manager Details ===")
mgr.show_details()
