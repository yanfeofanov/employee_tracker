import json
import os
from datetime import datetime
from models import Employee, TimeEntry

class PseudoDatabase:
    """
    Псевдо-база данных, которая хранит данные в JSON-файлах для persistence.
    """
    def __init__(self, data_dir='data'):
        """
        Инициализирует PseudoDatabase.

        Args:
            data_dir (str): Каталог для хранения файлов данных.
        """
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.employees_file = os.path.join(self.data_dir, 'employees.json')
        self.time_entries_file = os.path.join(self.data_dir, 'time_entries.json')
        self.metadata_file = os.path.join(self.data_dir, 'metadata.json')
        self.employees = {}  # employee_id -> Employee
        self.time_entries = []  # list of TimeEntry
        self.last_employee_id = 0
        self.load_data()

    def load_data(self):
        """
        Загружает данные из JSON-файлов в память.
        """
        # Load metadata
        if os.path.exists(self.metadata_file):
            try:
                with open(self.metadata_file, 'r') as f:
                    metadata = json.load(f)
                    self.last_employee_id = metadata.get('last_employee_id', 0)
            except json.JSONDecodeError:
                pass

        # Load employees
        if os.path.exists(self.employees_file):
            try:
                with open(self.employees_file, 'r') as f:
                    employees_data = json.load(f)
                    for emp_data in employees_data:
                        emp = Employee(**emp_data)
                        self.employees[emp.employee_id] = emp
                        # Update last_id if higher
                        try:
                            emp_id_int = int(emp.employee_id)
                            if emp_id_int > self.last_employee_id:
                                self.last_employee_id = emp_id_int
                        except ValueError:
                            pass
            except json.JSONDecodeError:
                # File is empty or invalid, skip
                pass

        # Load time entries
        if os.path.exists(self.time_entries_file):
            try:
                with open(self.time_entries_file, 'r') as f:
                    time_entries_data = json.load(f)
                    for te_data in time_entries_data:
                        check_in = datetime.fromisoformat(te_data['check_in'])
                        check_out = datetime.fromisoformat(te_data['check_out']) if te_data.get('check_out') else None
                        te = TimeEntry(te_data['employee_id'], check_in, check_out)
                        self.time_entries.append(te)
            except json.JSONDecodeError:
                # File is empty or invalid, skip
                pass

    def save_data(self):
        """
        Сохраняет текущие данные в JSON-файлы.
        """
        # Save metadata
        metadata = {'last_employee_id': self.last_employee_id}
        with open(self.metadata_file, 'w') as f:
            json.dump(metadata, f)

        # Save employees
        employees_data = [vars(emp) for emp in self.employees.values()]
        with open(self.employees_file, 'w') as f:
            json.dump(employees_data, f, default=str)

        # Save time entries
        time_entries_data = []
        for te in self.time_entries:
            data = {
                'employee_id': te.employee_id,
                'check_in': te.check_in.isoformat(),
                'check_out': te.check_out.isoformat() if te.check_out else None
            }
            time_entries_data.append(data)
        with open(self.time_entries_file, 'w') as f:
            json.dump(time_entries_data, f)

    def get_next_employee_id(self):
        """
        Генерирует следующий уникальный ID сотрудника.

        Returns:
            str: Новый ID.
        """
        self.last_employee_id += 1
        return str(self.last_employee_id)

    def add_employee(self, employee):
        """
        Добавляет сотрудника в базу данных.

        Args:
            employee (Employee): Экземпляр Employee для добавления.
        """
        self.employees[employee.employee_id] = employee
        self.save_data()

    def get_employee(self, employee_id):
        """
        Получает сотрудника по ID.

        Args:
            employee_id (str): ID сотрудника.

        Returns:
            Employee or None: Экземпляр Employee, если найден.
        """
        return self.employees.get(employee_id)

    def get_all_employees(self):
        """
        Получает всех сотрудников.

        Returns:
            list: Список экземпляров Employee.
        """
        return list(self.employees.values())

    def add_time_entry(self, time_entry):
        """
        Добавляет запись времени в базу данных.

        Args:
            time_entry (TimeEntry): Экземпляр TimeEntry для добавления.
        """
        self.time_entries.append(time_entry)
        self.save_data()

    def get_time_entries_for_employee(self, employee_id):
        """
        Получает записи времени для конкретного сотрудника.

        Args:
            employee_id (str): ID сотрудника.

        Returns:
            list: Список экземпляров TimeEntry.
        """
        return [entry for entry in self.time_entries if entry.employee_id == employee_id]

# Глобальный экземпляр
db = PseudoDatabase()