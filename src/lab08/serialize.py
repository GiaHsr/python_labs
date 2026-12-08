import json
from pathlib import Path
from src.lab08.models import student_from_dict, student_to_dict

def students_to_json(students, path):
    '''
    список записей студентов в JSON
    Args:
        students: список словарей с данными
        path: путь к выходному JSON-файлу
    '''
    data = [student_to_dict(s) for s in students]
    with Path(path).open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path):
    '''
    список студентов из JSON
    Args:
        path: путь к выходному JSON
    Returns:
        список словарей
    Raises:
        1 файл должен быть списком
        2 запись номер {i}: {e}
    '''
    with Path(path).open("r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("Файл должен быть списком")

    students = []

    for i, j in enumerate(data, start=1):
        try:
            students.append(student_from_dict(j))
        except ValueError as e:
            raise ValueError(f"запись номер {i}: {e}")

    return students
