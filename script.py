# Part 1: Here is the creation of the student class script \/
class Student:

    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades

    def add_grade(self, grade):
        self.grades.append(grade)

    def average_grade(self):
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
    
    def grades_tuple(self):
        return tuple(self.grades)
    
    # Notice how
# self.name
# self.email
# self.grades
# Are all instance attributes.

# Part 2: Create 3 Students
student1 = Student(
    "Tim",
    "tim@email.com",
    [88, 92, 95]
)

student2 = Student(
    "Sarah",
    "sarah@email.com",
    [78, 85, 89]
)

student3 = Student(
    "John",
    "john@email.com",
    [90, 91, 94]
)

# Part 3: Add grades
student1.add_grade(97)
student1.add_grade(93)

student2.add_grade(88)
student2.add_grade(91)

student3.add_grade(96)
student3.add_grade(99)

# Part 4: Display Information
students = [student1, student2, student3]

for student in students:
    student.display_info()
    print(f"Average: {student.average_grade():.2f}")
    print("-" * 30)

# Part 5: Dictionary and set integration is a requirement
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}

# function definition 

def get_student_by_email(email):
    return student_dict.get(email)

# implement newly created function

found_student = get_student_by_email("tim@email.com")

if found_student:
    found_student.display_info()

# Part 6: Set of unique grades, remember a set removes duplicates

unique_grades = set()

for student in students:
    unique_grades.update(student.grades)

print(unique_grades)

# Part 7: Tuple Practice

def grades_tuple(self):
    return tuple(self.grades)

# Part 7: Test

grades = student1.grades_tuple()

print(grades)

# Part 9: List Operations, remove the last grade

for student in students:
    student.grades.pop()

# Print the first AND last grades

for student in students:
    print(student.name)

    print("First grade:", student.grades[0])

    print("Last grade:", student.grades[-1])

# Print the number of grades each student has using length

    print("Number of grades:", len(student.grades))

    print("-" * 30)

# Bonus Email Validation:

import re

pattern = r"^[\w\.-]+@[\w\.-]+\.com$"

# Check for a valid email

if re.match(pattern, student1.email):
    print("Valid email")

try:
    grades[0] = 100
except TypeError:
    print("Tuples are immutable and cannot be changed.")