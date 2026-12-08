# Лабораторная работа 9 - «База данных» на CSV
## group.py
- **ensure_storage(path) — создать файл с заголовком**
- **load_students(path) -> list[dict] — прочитать все записи из CSV**
- **save_students(path, students) — перезаписать файл**


- **add_student(path, student: dict) — добавление студента** <br>
пример запуска:
```
python3 -m src.lab09.cli_students --db data/lab09/students.csv add --fio "Садыков Альмир" --birthdate 2007-12-18 --group "БИВТ-26-6-18" --gpa 5.0
```
вывод:
```
студент Садыков Альмир добавлен
```
![](../../images/lab_9/add.png)
- **list_students(path, sort_by=None) -> list[dict] — получить всех студентов** <br>
пример запуска:
```
python3 -m src.lab09.cli_students --db data/lab09/students.csv list --sort fio
```
вывод:
```
Радикова С. (БИВТ-26-6-18), 18 лет, GPA 3.70
Сабирова А. (БИВТ-26-6-1), 17 лет, GPA 4.10
Садыков А. (БИВТ-26-6-18), 18 лет, GPA 5.00
```
- **find_students(path, substr: str) -> list[dict] — поиск по подстроке в ФИО** <br>
пример запуска:
```
python3 -m src.lab09.cli_students --db data/lab09/students.csv find --q "аЛьмир" 
```
вывод:
```
Садыков А. (БИВТ-26-6-18), 18 лет, GPA 5.00
```
если искомого студента нет:
```
нет таких студентов
```
- **remove_student(path, fio: str) -> int — удаление по ФИО** <br>
пример запуска:
```
python3 -m src.lab09.cli_students --db data/lab09/students.csv remove --fio "Сабирова Аделина"
```
вывод:
```
удалено 1 записей
```
- __update_student(path, fio: str, **fields) -> bool — обновление существующей записи__ <br>
пример запуска:
```
python3 -m src.lab09.cli_students --db data/lab09/students.csv update --fio "Радикова САмира" --gpa 5.0 --group "БИВТ-26-6-18" 
```
вывод:
```
студент обновлён
```

## cli_students.py
- **add --fio ... --birthdate ... --group ... --gpa ...**
- **list [--sort fio|gpa]**
- **find --q <подстрока>**
- **remove --fio ... — печатает, сколько удалено**
- **update --fio ... [--gpa ...] [--group ...] [--birthdate ...]**s