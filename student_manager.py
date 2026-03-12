import re

# Part 1: Class Definition
class Student:
    def __init__(self, name, email, grades):
    
        self.name = name
        self.email = email
        self.grades = grades

    def add_grade(self, grade):
        self.grades.append(grade)

    def average_grade(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average Grade: {self.average_grade():.2f}")
        print("----------------------")

    def grades_tuple(self):
        return tuple(self.grades)

# Part 2: Working with Objects

# Create 3 student objects
student1 = Student("Alice Johnson", "alice@example.com", [85, 90])
student2 = Student("Bob Smith", "bob@example.com", [78, 82])
student3 = Student("Charlie Brown", "charlie@example.com", [92, 88])

students = [student1, student2, student3]

# Add two new grades to each student
student1.add_grade(95)
student1.add_grade(87)

student2.add_grade(80)
student2.add_grade(84)

student3.add_grade(91)
student3.add_grade(96)

# Display information for each student
for student in students:
    student.display_info()


# Part 3: Dictionary & Set Integration

# Create dictionary mapping email -> student object
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}


def get_student_by_email(email):
    student = student_dict.get(email)

    if student:
        print(f"Student found: {student.name}")
        return student
    else:
        print("Student not found.")
        return None


# Example lookup
get_student_by_email("alice@example.com")


# Create a set of all unique grades
unique_grades = set()

for student in students:
    unique_grades.update(student.grades)

print("Unique Grades:", unique_grades)


# Part 4: Tuple Practice

grades_tuple = student1.grades_tuple()

print("Grades as tuple:", grades_tuple)

# Demonstrate tuple immutability
try:
    grades_tuple[0] = 100
except TypeError:
    print("Tuples are immutable! Cannot modify tuple values.")


# Part 5: List Operations

for student in students:
    # Remove last grade
    removed_grade = student.grades.pop()
    print(f"{student.name} removed grade: {removed_grade}")

    # Access first and last grade
    print(f"First grade: {student.grades[0]}")
    print(f"Last grade: {student.grades[-1]}")

    # Print number of grades
    print(f"Total grades: {len(student.grades)}")

    print("----------------------")


# Part 6: Bonus

# Regex for validating emails
email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

for student in students:
    if re.match(email_pattern, student.email):
        print(f"{student.email} is a valid email")
    else:
        print(f"{student.email} is NOT valid")


# Count grades above 90
high_grades_count = 0

for student in students:
    for grade in student.grades:
        if grade > 90:
            high_grades_count += 1

print("Number of grades above 90:", high_grades_count)