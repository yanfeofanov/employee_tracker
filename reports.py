from database import db
from datetime import timedelta
from time_tracker import get_current_status

def generate_employee_report(employee_id):
    """
    Генерирует отчет для конкретного сотрудника.

    Args:
        employee_id (str): ID сотрудника.

    Returns:
        dict or None: Отчет с employee, time_entries, total_time.
    """
    employee = db.get_employee(employee_id)
    if not employee:
        return None
    time_entries = db.get_time_entries_for_employee(employee_id)
    total_time = timedelta()
    for entry in time_entries:
        if entry.check_out:
            total_time += entry.duration()
    return {
        'employee': employee,
        'time_entries': time_entries,
        'total_time': total_time
    }

def generate_all_employees_report():
    """
    Генерирует отчеты для всех сотрудников.

    Returns:
        list: Список отчетов сотрудников.
    """
    reports = []
    for employee in db.get_all_employees():
        report = generate_employee_report(employee.employee_id)
        if report:
            reports.append(report)
    return reports

def get_online_employees():
    """
    Получает список сотрудников, которые в данный момент в сети.

    Returns:
        list: Список сотрудников, у которых статус "В сети".
    """
    online = []
    for employee in db.get_all_employees():
        if get_current_status(employee.employee_id) == "В сети":
            online.append(employee)
    return online