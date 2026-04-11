from datetime import datetime

class Employee:
    """
    Представляет сотрудника в системе.
    """
    def __init__(self, employee_id, name, email, password):
        """
        Инициализирует экземпляр Employee.

        Args:
            employee_id (str): Уникальный идентификатор сотрудника.
            name (str): Полное имя сотрудника.
            email (str): Адрес электронной почты для аутентификации.
            password (str): Хэшированный пароль для безопасности.
        """
        self.employee_id = employee_id
        self.name = name
        self.email = email
        self.password = password

class TimeEntry:
    """
    Представляет запись времени для входа/выхода сотрудника.
    """
    def __init__(self, employee_id, check_in, check_out=None):
        """
        Инициализирует экземпляр TimeEntry.

        Args:
            employee_id (str): ID сотрудника.
            check_in (datetime): Время входа.
            check_out (datetime, optional): Время выхода. По умолчанию None.
        """
        self.employee_id = employee_id
        self.check_in = check_in
        self.check_out = check_out

    def duration(self):
        """
        Вычисляет продолжительность между входом и выходом.

        Returns:
            timedelta or None: Продолжительность, если выход отмечен, иначе None.
        """
        if self.check_out:
            return self.check_out - self.check_in
        return None