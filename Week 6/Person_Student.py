
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


class Student(Person):
    def __init__(self, name, age, student_id, grade):
        super().__init__(name, age)
        self.student_id = student_id
        self.grade = grade

    def display_info(self):
        
        super().display_info()
        print(f"Student ID: {self.student_id}")
        print(f"Grade: {self.grade}")

student1 = Student("Bhupal", 25, "WIL08714", "A")
student1.display_info()
