class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks  

    def calculate_total_percentage(self):
        total_marks = sum(self.marks.values())
        percentage = (total_marks / (len(self.marks) * 100)) * 100
        return percentage

    def display_details(self):
        print(f"Student Name: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"Percentage: {self.calculate_total_percentage():.2f}%")


marks = {"English": 90, "Maths": 79, "Science": 60}
student1 = Student("Bhupal", marks)
student1.display_details()
