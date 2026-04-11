from auth import authenticate, register_employee
from time_tracker import check_in, check_out, get_current_status, get_session_duration
from reports import generate_employee_report, generate_all_employees_report, get_online_employees
from utils import format_duration, format_datetime

def main():
    """
    Главная точка входа для приложения Employee Tracker.
    Предоставляет консольное меню для регистрации и входа.
    """
    print("Добро пожаловать в Систему отслеживания сотрудников")

    while True:
        print("\n1. Регистрация")
        print("2. Вход")
        print("3. Выход")
        choice = input("Выберите опцию: ")

        if choice == '1':
            name = input("Имя: ")
            email = input("Email: ")
            password = input("Пароль: ")
            employee = register_employee(name, email, password)
            if employee:
                print(f"Регистрация успешна. Ваш ID: {employee.employee_id}")
            else:
                print("Email уже существует")

        elif choice == '2':
            email = input("Email: ")
            password = input("Пароль: ")
            employee = authenticate(email, password)
            if employee:
                print(f"Добро пожаловать, {employee.name}")
                employee_menu(employee)
            else:
                print("Неверные учетные данные")

        elif choice == '3':
            break
        else:
            print("Неверный выбор")

def employee_menu(employee):
    """
    Меню сотрудника для отметки входа/выхода и отчетов.

    Args:
        employee (Employee): Вошедший сотрудник.
    """
    while True:
        status = get_current_status(employee.employee_id)
        session_duration = get_session_duration(employee.employee_id)
        duration_str = format_duration(session_duration) if session_duration else "Н/Д"
        print(f"\nТекущий статус: {status}")
        print(f"Время в сессии: {duration_str}")
        print("1. Отметить вход")
        print("2. Отметить выход")
        print("3. Просмотреть отчет")
        print("4. Просмотреть онлайн сотрудников")
        print("5. Выход")
        choice = input("Выберите опцию: ")

        if choice == '1':
            entry = check_in(employee.employee_id)
            if entry:
                print(f"Вход отмечен в {format_datetime(entry.check_in)}")
            else:
                print("Уже отмечено вход")

        elif choice == '2':
            entry = check_out(employee.employee_id)
            if entry:
                print(f"Выход отмечен в {format_datetime(entry.check_out)}")
            else:
                print("Не отмечено вход")

        elif choice == '3':
            report = generate_employee_report(employee.employee_id)
            if report:
                print(f"Сотрудник: {report['employee'].name}")
                print(f"Общее время: {format_duration(report['total_time'])}")
                print("Записи времени:")
                for entry in report['time_entries']:
                    check_in_str = format_datetime(entry.check_in)
                    check_out_str = format_datetime(entry.check_out) if entry.check_out else "Н/Д"
                    duration_str = format_duration(entry.duration())
                    print(f"  {check_in_str} - {check_out_str} ({duration_str})")
            else:
                print("Отчет недоступен")

        elif choice == '4':
            online_employees = get_online_employees()
            if online_employees:
                print("Сотрудники в сети:")
                for emp in online_employees:
                    print(f"  {emp.name} ({emp.employee_id})")
            else:
                print("Нет сотрудников в сети")

        elif choice == '5':
            break
        else:
            print("Неверный выбор")

if __name__ == "__main__":
    main()