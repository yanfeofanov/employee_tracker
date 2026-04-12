import hashlib
import os

# Форматирует timedelta duration как ЧЧ:ММ:СС.
# Args:
#     duration (timedelta or None): Продолжительность для форматирования.
# Returns:
#     str: Отформатированная строка.
def format_duration(duration):
    if duration is None:
        return "Рабочий день не начался"
    total_seconds = int(duration.total_seconds())
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

# Форматирует datetime как ГГГГ-ММ-ДД ЧЧ:ММ:СС.
# Args:
#     dt (datetime): Datetime для форматирования.
# Returns:
#     str: Отформатированная строка.
def format_datetime(dt):
    return dt.strftime("%Y-%m-%d %H:%M:%S")

# Хэширует пароль с PBKDF2 и солью.
# Args:
#     password (str): Пароль в открытом виде.
#     salt (bytes or str, optional): Соль. Генерируется, если None.
# Returns:
#     str: Соль + хэшированный пароль.
def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(32)  # Generate random salt
    else:
        salt = salt.encode('utf-8') if isinstance(salt, str) else salt
    hashed = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt.hex() + ':' + hashed.hex()

# Проверяет пароль по сохраненному хэшу.
# Args:
#     stored_password (str): Сохраненная соль:хэш.
#     provided_password (str): Пароль в открытом виде.
# Returns:
#     bool: True, если совпадает.
def verify_password(stored_password, provided_password):
    salt, hashed = stored_password.split(':')
    return hash_password(provided_password, salt) == stored_password