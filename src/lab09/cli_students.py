import argparse
import sys
from src.lab08.models import format_student, make_student
from src.lab09.group import add_student, find_students, list_students, remove_student, update_student


def main():
    parser = argparse.ArgumentParser(description="CLI-утилита")
    parser.add_argument("--db", default="data/lab09/students.csv", help="путь к CSV")
    
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    add = subparsers.add_parser("add", help="добавить человека")
    add.add_argument("--fio", required=True, help="ФИО")
    add.add_argument("--birthdate", required=True, help="даата рождения YYYY-MM-DD")
    add.add_argument("--group", required=True, help="группа")
    add.add_argument("--gpa", required=True, type=float, help="средний балл")

    lst = subparsers.add_parser("list", help="вывести список студентов")
    lst.add_argument("--sort", choices=["fio", "gpa"], default=None, help="параметр сортировки: fio или gpa")

    find = subparsers.add_parser("find", help="найти подстроку в ФИО")
    find.add_argument("--q", required=True, help="подстрока")

    remove = subparsers.add_parser("remove", help="удалить по ФИО")
    remove.add_argument("--fio", required=True, help="ФИО")

    update = subparsers.add_parser("update", help="обновить")
    update.add_argument("--fio", required=True, help="ФИО")
    update.add_argument("--gpa", type=float, default=None, help="новый GPA")
    update.add_argument("--group", default=None, help="новая группа")
    update.add_argument("--birthdate", default=None, help="новая дата рождения")
            
    args = parser.parse_args()
    path = args.db
    try:
        if args.command == "add":
            student = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(path, student)
            print(f"студент {args.fio} добавлен")

        elif args.command == "list":
            for i in list_students(path, sort_by=args.sort):
                print(format_student(i))

        elif args.command == "find":
            ans = 0
            for i in find_students(path, args.q):
                print(format_student(i))
                ans += 1
            if not ans:
                print("нет таких студентов")
            
    
        elif args.command == "remove":
            count = remove_student(path, args.fio)
            print(f"удалено {count} записей")

        elif args.command == "update":
            fields = {}
            for key in ("gpa", "group", "birthdate"):
                value = getattr(args, key)

                if value is not None:
                    fields[key] = value

            if update_student(path, args.fio, **fields):
                print("студент обновлён")
            else:
                print("не найдено")

    except (ValueError, KeyError, FileNotFoundError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)



if __name__ == "__main__":
    main()