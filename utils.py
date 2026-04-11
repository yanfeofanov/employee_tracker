import hashlib
import os

def format_duration(duration):
    """
    Форматирует timedelta duration как ЧЧ:ММ:СС.

    Args:
        duration (timedelta or None): Продолжительность для форматирования.

    Returns:
        str: Отформатированная строка.
    """
    if duration is None:
        return "Н/Д"
    total_seconds = int(duration.total_seconds())
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

def format_datetime(dt):
    """
    Форматирует datetime как ГГГГ-ММ-ДД ЧЧ:ММ:СС.

    Args:
        dt (datetime): Datetime для форматирования.

    Returns:
        str: Отформатированная строка.
    """
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def hash_password(password, salt=None):
    """
    Хэширует пароль с PBKDF2 и солью.

    Args:
        password (str): Пароль в открытом виде.
        salt (bytes or str, optional): Соль. Генерируется, если None.

    Returns:
        str: Соль + хэшированный пароль.
    """
    if salt is None:
        salt = os.urandom(32)  # Generate random salt
    else:
        salt = salt.encode('utf-8') if isinstance(salt, str) else salt
    hashed = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt.hex() + ':' + hashed.hex()

def verify_password(stored_password, provided_password):
    """
    Проверяет пароль по сохраненному хэшу.

    Args:
        stored_password (str): Сохраненная соль:хэш.
        provided_password (str): Пароль в открытом виде.

    Returns:
        bool: True, если совпадает.
    """
    salt, hashed = stored_password.split(':')
    return hash_password(provided_password, salt) == stored_password