import csv
from pathlib import Path
from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student, student_to_dict


def ensure_storage(path):
    if not path.exists():
        with Path(path).open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(STUDENT_FIELDS)


def load_students(path):
    rows = []
    with Path(path).open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(STUDENT_FIELDS):
            raise ValueError("неправильный заголовок")

        for row in reader:
            if None in row or None in row.values():
                raise ValueError("неправильное количество столбцов")

            try:
                rows.append(student_from_dict(row))
            except ValueError as e:
                raise ValueError(f"{e}")
            
    return rows


def save_students(path, students):
    ans = []
    for i in students:
        try:
           ans.append(student_to_dict(i))
        except ValueError as e:
            raise ValueError(f"{e}")

    with Path(path).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(ans)

        


def list_students(path, sort_by=None):
    students = load_students(path)
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"неверный параметр сортировки")

    if sort_by is None:
        return students

    return sorted(students, key=lambda s: s[sort_by])



def add_student(path, student):
    validate_student(student)
    students = load_students(path)

    for i in students:
        if i["fio"] == student["fio"]:
            raise ValueError("такой студент уже есть")

    students.append(student)
    save_students(path, students)


def find_students(path, substr):
    rows = load_students(path)

    if not isinstance(substr, str):
        raise ValueError("substr должнo быть строкой")
    
    return [r for r in rows if substr.lower() in r["fio"].lower()]


def remove_student(path, fio):
    rows = load_students(path)
    ans = 0
    if len(fio.strip()) == 0:
        raise ValueError("не ввели фио")
    if not isinstance(fio, str):
        raise ValueError("фио не строка")
    
    new = []

    for r in rows:
        if r["fio"] == fio.strip():
            ans += 1
        else:
            new.append(r)

    save_students(path, new)
    return ans



def update_student(path, fio, **fields):
    if len(fio.strip()) == 0:
        raise ValueError("не ввели фио")
    if not isinstance(fio, str):
        raise ValueError("фио не строка")

    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(key)

    students = load_students(path)
    for i in students:
        if i["fio"] == fio:
            i.update(fields)
            validate_student(i)
            save_students(path, students)
            return True

    return False

