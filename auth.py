from database import db
from models import Employee
import re
import hashlib
import secrets

# Проверяет корректность email с помощью регулярного выражения.
# Args:
#     email (str): Email для проверки.
# Returns:
#     bool: True, если email корректный, иначе False.
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# Проверяет корректность имени.
# Args:
#     name (str): Имя для проверки.
# Returns:
#     bool: True, если имя корректное, иначе False.
def is_valid_name(name):
    if not name or len(name.strip()) < 2:
        return False
    # Разрешаем буквы (включая кириллицу), пробелы и дефисы
    pattern = r'^[\w\s\-ёЁ]{2,50}$'
    return re.match(pattern, name) is not None

# Проверяет корректность пароля.
# Args:
#     password (str): Пароль для проверки.
# Returns:
#     bool: True, если пароль корректный, иначе False.
def is_valid_password(password):
    if not password or len(password) < 3:
        return False
    return True

# Хеширует пароль с солью.
# Args:
#     password (str): Пароль в открытом виде.
# Returns:
#     str: Хешированный пароль в формате 'salt$hash'.
def hash_password(password):
    salt = secrets.token_hex(16)
    hash_obj = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
    hash_hex = hash_obj.hex()
    return f"{salt}${hash_hex}"

# Проверяет пароль против хеша.
# Args:
#     password (str): Пароль в открытом виде.
#     password_hash (str): Хешированный пароль.
# Returns:
#     bool: True, если пароль совпадает.
def verify_password(password, password_hash):
    salt, hash_hex = password_hash.split('$')
    hash_obj = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
    return hash_obj.hex() == hash_hex

# Аутентифицирует сотрудника по email и паролю.
# Args:
#     email (str): Email сотрудника.
#     password (str): Пароль в открытом виде.
# Returns:
#     Employee or None: Экземпляр Employee, если аутентифицирован.
def authenticate(email, password):
    for employee in db.get_all_employees():
        if employee.email == email and verify_password(password, employee.password):
            return employee
    return None

# Регистрирует нового сотрудника с автоматически сгенерированным ID.
# Args:
#     name (str): Имя сотрудника.
#     email (str): Email сотрудника.
#     password (str): Пароль в открытом виде.
# Returns:
#     Employee or None: Созданный Employee, если зарегистрирован, иначе None.
def register_employee(name, email, password):
    # Check if name is valid
    if not is_valid_name(name):
        return None  # Invalid name format
    # Check if email is valid
    if not is_valid_email(email):
        return None  # Invalid email format
    # Check if password is valid
    if not is_valid_password(password):
        return None  # Invalid password format
    # Check if email already exists
    for emp in db.get_all_employees():
        if emp.email == email:
            return None  # Email already exists
    employee_id = db.get_next_employee_id()
    hashed_password = hash_password(password)
    employee = Employee(employee_id, name, email, hashed_password)
    db.add_employee(employee)
    return employee