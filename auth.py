from database import db
from models import Employee

def authenticate(email, password):
    """
    Аутентифицирует сотрудника по email и паролю.

    Args:
        email (str): Email сотрудника.
        password (str): Пароль в открытом виде.

    Returns:
        Employee or None: Экземпляр Employee, если аутентифицирован.
    """
    for employee in db.get_all_employees():
        if employee.email == email and employee.password == password:
            return employee
    return None

def register_employee(name, email, password):
    """
    Регистрирует нового сотрудника с автоматически сгенерированным ID.

    Args:
        name (str): Имя сотрудника.
        email (str): Email сотрудника.
        password (str): Пароль в открытом виде.

    Returns:
        Employee or None: Созданный Employee, если зарегистрирован, иначе None.
    """
    # Check if email already exists
    for emp in db.get_all_employees():
        if emp.email == email:
            return None  # Email already exists
    employee_id = db.get_next_employee_id()
    employee = Employee(employee_id, name, email, password)
    db.add_employee(employee)
    return employee