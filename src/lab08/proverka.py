from src.lab08.models import *
from src.lab08.serialize import *

s1 = make_student(
    "Иванов Иван Иванович",
    "2007-05-14",
    "БИВТ-26-6-1",
    4.3
)

print(s1)
print(format_student(s1))
print(student_age(s1, "2023-12-12"))

students = students_from_json("data/lab08/students_input.json")

students_to_json(
    students,
    "data/lab08/students_output.json"
)

print(students)

print(
    students == students_from_json(
        "data/lab08/students_output.json"
    )
)

try:
    make_student("Иванов Иван", "2003-02-30", "БИВТ", 4.3)
except ValueError as e:
    print(e)

try:
    make_student("Иванов Иван", "2007-05-14", "БИВТ", 7)
except ValueError as e:
    print(e)

try:
    students_from_json("data/lab08/students_bad.json")
except ValueError as e:
    print(e)


print(s1["gpa"])