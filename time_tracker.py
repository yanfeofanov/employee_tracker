from datetime import datetime
from database import db
from models import TimeEntry

# Отмечает вход сотрудника.
# Args:
#     employee_id (str): ID сотрудника.
# Returns:
#     TimeEntry: Созданная запись времени.
def check_in(employee_id):
    check_in_time = datetime.now()
    time_entry = TimeEntry(employee_id, check_in_time)
    db.add_time_entry(time_entry)
    return time_entry

# Отмечает выход сотрудника.
# Args:
#     employee_id (str): ID сотрудника.
# Returns:
#     TimeEntry or None: Обновленная запись времени, если выход отмечен, иначе None.
def check_out(employee_id):
    time_entries = db.get_time_entries_for_employee(employee_id)
    if not time_entries:
        return None
    last_entry = time_entries[-1]
    if last_entry.check_out is None:
        last_entry.check_out = datetime.now()
        return last_entry
    return None  # Already checked out

# Получает текущий статус входа сотрудника.
# Args:
#     employee_id (str): ID сотрудника.
# Returns:
#     str: Сообщение о статусе.
def get_current_status(employee_id):
    time_entries = db.get_time_entries_for_employee(employee_id)
    if not time_entries:
        return "Не в сети"
    last_entry = time_entries[-1]
    if last_entry.check_out is None:
        return "В сети"
    return "Не в сети"

# Получает продолжительность текущей сессии.
# Args:
#     employee_id (str): ID сотрудника.
# Returns:
#     timedelta or None: Продолжительность с момента check_in, если в сети.
def get_session_duration(employee_id):
    time_entries = db.get_time_entries_for_employee(employee_id)
    if not time_entries:
        return None
    last_entry = time_entries[-1]
    if last_entry.check_out is None:
        return datetime.now() - last_entry.check_in
    return None