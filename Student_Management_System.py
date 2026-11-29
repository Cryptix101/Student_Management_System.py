
class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email
        self.age = age
        self.department = department

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Email: {self.__email}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")

    def calculate_result(self, *marks):
        if len(marks) == 0:
            return 0

        total = sum(marks)
        average = total / len(marks)
        return average

    def get_student_type(self):
        return "General Student"


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester

    def display_info(self):
        super().display_info()
        print(f"Semester: {self.semester}")

    def get_student_type(self):
        return "Undergraduate Student"


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

    def display_info(self):
        super().display_info()
        print(f"Research Topic: {self.research_topic}")

    def get_student_type(self):
        return "Graduate Student"


# Creating Objects

student1 = UndergraduateStudent(
    "Rahim",
    "UG-101",
    "rahim@example.com",
    20,
    "Computer Science",
    "5th Semester"
)

student2 = GraduateStudent(
    "Karim",
    "GR-201",
    "karim@example.com",
    25,
    "Computer Science",
    "Artificial Intelligence"
)


# Display Student Information

print("===== Undergraduate Student =====")
student1.display_info()
print("Student Type:", student1.get_student_type())
print("Average Marks:", student1.calculate_result(80, 85, 90))

print("\n===== Graduate Student =====")
student2.display_info()
print("Student Type:", student2.get_student_type())
print("Average Marks:", student2.calculate_result(88, 92, 85, 90))


# Polymorphism

print("\n===== Polymorphism =====")

students = [student1, student2]

for student in students:
    print(student.name, "->", student.get_student_type())

