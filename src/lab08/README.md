# Лабораторная работа 8 - Модель данных без классов
## models.py
### STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")
### Реализуемые функции:
- make_student(fio, birthdate, group, gpa) -> dict <br>


создает студента, например:<br>
```
student = make_student(
    "Иванов Иван Иванович",
    "2007-05-14",
    "БИВТ-26-6-1",
    4.3,
)
```
{'fio': 'Иванов Иван Иванович', 'birthdate': '2007-05-14', 'group': 'БИВТ-26-6-1', 'gpa': 4.3}
- validate_student(rec: dict) -> None <br>


проверяет следующие условия:<br>
1 передан словарь<br>
2 нет лишних ключей<br>
3 все ключи из STUDENT_FIELDS есть<br>
4 ФИО - непустая строка<br>
5 Группа - непустая строка<br>
6 ДР - строка<br>
7 существующая дата<br>
8 неверный формат даты<br>
9 дата рождения не может быть в будущем<br>
10 gpa - int or float<br>
11 gpa входит в 0..5<br>


- student_age(rec: dict, today=None) -> int - полных лет на дату today
- format_student(rec: dict) -> str - красивый вывод

пример запуска:
```
print(format_student(student))
```
вывод:
```
Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30
```

- student_to_dict(rec: dict) -> dict - копия записи
- student_from_dict(d: dict) -> dict - десериализация


пример запуска:
```
std = {
    'fio': "Сабирова Аделина Раисовна",
    'age': 17,
    'birthdate': "2009-02-03",
    'group': "БИВТ-26-6-1",
    'gpa': 4.1,
    'city': "Казань"
}
student2 = student_from_dict(std)
print(student2)
print(format_student(student2))
```

вывод:
```
{'fio': 'Сабирова Аделина Раисовна', 'birthdate': '2009-02-03', 'group': 'БИВТ-26-6-1', 'gpa': 4.1}
Сабирова А.Р. (БИВТ-26-6-1), 17 лет, GPA 4.10
```
## serialize.py
### students_to_json(students, path)
сохраняет список записей в JSON: массив объектов, ensure_ascii=False, indent=2 <br>
пример запуска:
```
ans = [
    {'fio': 'Сабирова Аделина Раисовна', 
    'birthdate': '2009-02-03', 
    'group': 'БИВТ-26-6-1', 
    'gpa': 4.3
    }, 
    {'fio': 'Садыков Альмир Динарович', 
    'birthdate': '2007-12-18', 
    'group': 'БИВТ-26-6-18', 
    'gpa': 5
    }, 
    {'fio': 'Радикова Самира Радиковна', 
    'birthdate': '2008-09-16', 
    'group': 'БИВТ-26-6-18', 
    'gpa': 4.7
    }]
students_to_json(students, r"data/lab08/students_output.json")
```

результат: <br>
![](../../images/lab_8/to_json.png)

### students_from_json(path) -> list[dict]
читает JSON-массив
```
print(students_from_json(r"data/lab08/students_output.json"))
```

если ошибка, то сразу raise и выводится "запись номер {i}: {e}"ы <br>
например:
```
print(students_from_json(r"data/lab08/students_bad.json"))
```
```
ValueError: Запись номер 1: Такой даты не существует
```