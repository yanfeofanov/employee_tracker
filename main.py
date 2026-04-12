from auth import authenticate, register_employee, is_valid_email, is_valid_name, is_valid_password
from time_tracker import check_in, check_out, get_current_status, get_session_duration
from reports import generate_employee_report, generate_all_employees_report, get_online_employees
from utils import format_duration, format_datetime
import os
import time
import threading
import sys
import msvcrt

# Глобальная переменная для хранения текущего времени сессии
current_session_duration = None
current_status = None

# Функция для автоматического обновления времени сессии
def update_session_time(employee_id):
    global current_session_duration, current_status
    while True:
        current_status = get_current_status(employee_id)
        session_duration = get_session_duration(employee_id)
        current_session_duration = format_duration(session_duration) if session_duration else "Рабочий день не начался"
        time.sleep(1)  # Обновляем каждую секунду

# Функция для чтения ввода с таймаутом
def input_with_timeout(timeout):
    start_time = time.time()
    input_str = ""
    while True:
        if msvcrt.kbhit():
            char = msvcrt.getche()
            if char == b'\r':  # Enter
                print()  # Переход на новую строку
                return input_str
            elif char == b'\x08':  # Backspace
                if input_str:
                    input_str = input_str[:-1]
                    print('\b \b', end='', flush=True)
            else:
                input_str += char.decode('utf-8')
        if time.time() - start_time > timeout:
            return None

# Функция для очистки буфера клавиатуры
def clear_keyboard_buffer():
    while msvcrt.kbhit():
        msvcrt.getch()
import threading

# Главная точка входа для приложения Employee Tracker.
# Предоставляет консольное меню для регистрации и входа.
def main():
    print("Добро пожаловать в тайм трекер")

    while True:
        print("\n1. Регистрация")
        print("2. Вход")
        print("3. Выход")
        choice = input("Выберите опцию: ")

        if choice == '1':
            os.system('cls' if os.name == 'nt' else 'clear')
            while True:
                name = input("Имя: ")
                if is_valid_name(name):
                    break
                else:
                    print("Неверный формат имени.")
            while True:
                email = input("Email: ")
                if is_valid_email(email):
                    break
                else:
                    print("Неверный формат email. Попробуйте снова.")
            while True:
                password = input("Пароль: ")
                if is_valid_password(password):
                    break
                else:
                    print("Пароль должен быть минимум 3 символа.")
            employee = register_employee(name, email, password)
            if employee:
                print(f"Регистрация успешна. Ваш ID: {employee.employee_id}")
            else:
                print("Email уже существует")

        elif choice == '2':
            os.system('cls' if os.name == 'nt' else 'clear')
            while True:
                email = input("Email: ")
                if is_valid_email(email):
                    break
                else:
                    print("Неверный формат email. Попробуйте снова.")
            while True:
                password = input("Пароль: ")
                if is_valid_password(password):
                    break
                else:
                    print("Пароль должен быть минимум 3 символа.")
            employee = authenticate(email, password)
            if employee:
                print(f"Добро пожаловать, {employee.name}")
                employee_menu(employee)
            else:
                print("Неверные учетные данные")

        elif choice == '3':
            os.system('cls' if os.name == 'nt' else 'clear')
            break
        else:
            print("Неверный выбор")

# Меню сотрудника для отметки входа/выхода и отчетов.
# Args:
#     employee (Employee): Вошедший сотрудник.
def employee_menu(employee):
    global current_session_duration, current_status
    
    # Запускаем поток для автоматического обновления времени
    update_thread = threading.Thread(target=update_session_time, args=(employee.employee_id,), daemon=True)
    update_thread.start()
    
    while True:
        # Очищаем экран и показываем меню
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # Используем глобальные переменные для отображения актуального времени
        status = current_status if current_status else get_current_status(employee.employee_id)
        duration_str = current_session_duration if current_session_duration else "Рабочий день не начался"
        
        print(f"\nТекущий статус: {status}")
        print(f"Время в сессии: {duration_str}")
        print("1. Отметить вход")
        print("2. Отметить выход")
        print("3. Просмотреть отчет")
        print("4. Просмотреть онлайн сотрудников")
        print("5. Выход")
        print("Выберите опцию: ", end='', flush=True)
        
        # Очищаем буфер клавиатуры перед вводом
        clear_keyboard_buffer()
        
        # Ждем ввод с таймаутом 5 секунд
        choice = input_with_timeout(5)
        
        if choice is None:
            # Таймаут - просто перерисовываем меню
            continue
        elif choice == '1':
            os.system('cls' if os.name == 'nt' else 'clear')
            entry = check_in(employee.employee_id)
            if entry:
                print(f"Вход отмечен в {format_datetime(entry.check_in)}")
            else:
                print("Уже отмечено вход")
            time.sleep(2)
            clear_keyboard_buffer()

        elif choice == '2':
            os.system('cls' if os.name == 'nt' else 'clear')
            entry = check_out(employee.employee_id)
            if entry:
                print(f"Выход отмечен в {format_datetime(entry.check_out)}")
            else:
                print("Не отмечено вход")
            time.sleep(2)
            clear_keyboard_buffer()

        elif choice == '3':
            # Очищаем буфер перед входом в отчет
            clear_keyboard_buffer()
            while True:
                os.system('cls' if os.name == 'nt' else 'clear')
                report = generate_employee_report(employee.employee_id)
                if report:
                    print(f"Сотрудник: {report['employee'].name}")
                    print(f"Общее время: {format_duration(report['total_time'])}")
                    print("Записи времени:")
                    for entry in report['time_entries']:
                        check_in_str = format_datetime(entry.check_in)
                        if entry.check_out:
                            check_out_str = format_datetime(entry.check_out)
                            duration_str = format_duration(entry.duration())
                        else:
                            check_out_str = "Активна"
                            from datetime import datetime
                            duration_str = format_duration(datetime.now() - entry.check_in)
                        print(f"  {check_in_str} - {check_out_str} ({duration_str})")
                else:
                    print("Отчет недоступен")
                print("\nНажмите Enter для выхода из отчета...")
                
                # Ждем Enter с таймаутом 2 секунды для обновления
                if input_with_timeout(2) is not None:
                    break  # Выход из отчета при нажатии Enter

        elif choice == '4':
            os.system('cls' if os.name == 'nt' else 'clear')
            online_employees = get_online_employees()
            if online_employees:
                print("Сотрудники в сети:")
                for emp in online_employees:
                    print(f"  {emp.name} ({emp.employee_id})")
            else:
                print("Нет сотрудников в сети")
            input("Нажмите Enter для продолжения...")
            clear_keyboard_buffer()

        elif choice == '5':
            os.system('cls' if os.name == 'nt' else 'clear')
            break
        else:
            print("Неверный выбор")
            time.sleep(1)
            clear_keyboard_buffer()

if __name__ == "__main__":
    main()