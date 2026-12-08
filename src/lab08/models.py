from datetime import datetime

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")

def make_student(fio, birthdate, group, gpa) -> dict:
    '''
    Создание записи студента

    Args:
        fio: ФИО студента
        birthdate: дата рождения в формате YYYY-MM-DD
        group: название группы
        gpa: от 0 до 5
    
    Returns:
        словарь с данными
    '''
    d = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}
    validate_student(d)
    return d


def validate_student(rec):
    '''
    Проверка данных
    Args:
        rec: словарь с данными студента
    Raises: ValueError
        1 передан не словарь
        2 лишний ключ
        3 не хватает ключа
        4 ФИО должно быть строкой
        5 группа должна быть строкой
        6 пустая строка ФИО
        7 пустая строка группы
        8 ДР не строка
        9 такой даты не существует
        10 неверный формат даты
        11 дата рождения не может быть в будущем
        12 gpa - недопустимый тип данных
        13 gpa не входит в допустимые рамки значений
    '''

    if not isinstance(rec, dict):
        raise ValueError("Это должно быть словарём")

    for i in STUDENT_FIELDS:
        if i not in rec:
            raise ValueError(f"no {i}")
    for key in rec:
        if key not in STUDENT_FIELDS:
            raise ValueError(f"Ключа {key} не должно быть в словаре")
    
    if not isinstance(rec["fio"], str):
        raise ValueError("ФИО должно быть строкой")
    if not isinstance(rec["group"], str):
        raise ValueError("Группа должна быть строкой")
    if len(rec["fio"].strip()) == 0:
        raise ValueError("Пустая строка ФИО")
    if len(rec["group"].strip()) == 0:
        raise ValueError("Пустая строка группы")

    if not isinstance(rec["birthdate"], str):
        raise ValueError("ДР не строка")

    try:
        birth = datetime.strptime(rec["birthdate"], "%Y-%m-%d")
    except ValueError:
        raise ValueError("Такой даты не существует")

    if birth.strftime("%Y-%m-%d") != rec["birthdate"]:
            raise ValueError("Неверный формат даты")
    
    if birth > datetime.today():
        raise ValueError("Дата рождения не может быть в будущем")

    if not (isinstance(rec["gpa"], int) or isinstance(rec["gpa"], float)) or isinstance(rec["gpa"], bool):
        raise ValueError("gpa - недопустимый тип данных")
    if not (0 <= rec["gpa"] <= 5):
        raise ValueError(f"gpa - {rec['gpa']} - не входит в допустимые рамки значений")

def student_age(rec, today=None):
    '''
    вычисление возраста
    Args:
        rec: словарь с данными
        today: дата, в которую нужно узнать возраст defaults: datetime.today()
    Returns:
        количество лет
    Raises: ValueError
        даты не существует 2 шт
    '''
    if not today:
        today = datetime.today()
    else:
        try:
            today = datetime.strptime(today, "%Y-%m-%d")
        except ValueError:
            raise ValueError(f"даты 'сегодня' {today} не существует")

    
    birthdate = rec["birthdate"]
    try:
        datetime.strptime(birthdate, "%Y-%m-%d")
    except ValueError:
        raise ValueError(f"даты рождения {birthdate} не существует")

    dr = datetime.strptime(birthdate, "%Y-%m-%d")
    age = today.year - dr.year
    if (today.month, today.day) < (dr.month, dr.day):
        age -= 1

    return age

def format_student(rec):
    '''
    красивый вывод данных
        "Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30"
    Args:
        rec: словарь с данными
    Returns:
        красивая готовая строка
    Raises: ValueError
        неверные данные записи
    '''
    validate_student(rec)

    fio = rec["fio"].title().split()
    group = rec["group"].upper()
    gpa = rec["gpa"]

    age = student_age(rec)

    initials = ""
    for i in fio[1:]:
        initials += i[0] + "."

    name = f"{fio[0]} {initials}".strip()

    return f"{name} ({group}), {age} лет, GPA {gpa:.2f}"

def student_to_dict(rec):
    '''
    копия словаря
    Args:
        rec: словарь с данными
    Returns:
        словарь
    Raises: ValueError
        неверные данные записи
    '''
    validate_student(rec)
    d = dict(rec)

    return d

def student_from_dict(d):
    '''
    словарь в студента
    Args:            
        d: словарь с данными
    Returns:
        словарь
    Raises: ValueError
        1 ввели не словарь
        2 не хватает данных
        3 gpa недопустимый тип данных
        4 gpa невозможно преобразовать в число
        '''
    ans = {}
    if not isinstance(d, dict):
        raise ValueError("ввели не словарь")
    for i in STUDENT_FIELDS:
        if not i in d:
            raise ValueError(f"не хватает данных, нет {i}")

        if i == "gpa": 
            if isinstance(d[i], bool):
                raise ValueError(f"gpa - {d[i]} недопустимый тип данных")

            try:
                ans[i] = float(d[i])
            except (ValueError, TypeError):
                raise ValueError(f"gpa - {d[i]} невозможно преобразовать в число")
            
            continue
        ans[i] = d[i]

    validate_student(ans)
    return ans