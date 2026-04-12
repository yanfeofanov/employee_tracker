import tkinter as tk
from tkinter import ttk, messagebox

# Импортируем модули проекта
try:
    from auth import authenticate, register_employee
    from time_tracker import check_in, check_out, get_current_status, get_session_duration
    from reports import generate_employee_report, get_online_employees
    from utils import format_duration, format_datetime
except ImportError as e:
    print(f"Ошибка импорта: {e}")
    print("Убедитесь, что все файлы (auth.py, time_tracker.py, reports.py, utils.py) находятся в той же папке")
    input("Нажми Enter для выхода...")
    exit(1)

class EmployeeTrackerApp:
    def __init__(self, root):
        self.root = root
        self.current_employee = None
        self.update_running = True
        self.update_job = None  # Для хранения ID задачи обновления
        
        self.root.title("Система отслеживания сотрудников")
        self.root.geometry("600x600")
        self.root.resizable(True, True)
        
        # Центрируем окно
        self.center_window()
        
        # Показываем экран входа
        self.show_login_screen()
        
    def center_window(self):
        """Центрирует окно на экране"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def clear_window(self):
        """Очищает все виджеты из окна"""
        for widget in self.root.winfo_children():
            widget.destroy()
            
    def show_login_screen(self):
        """Показывает экран входа/регистрации"""
        self.clear_window()
        
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Заголовок
        title_label = ttk.Label(main_frame, text="Добро пожаловать!", font=('Arial', 24, 'bold'))
        title_label.pack(pady=10)
        
        subtitle_label = ttk.Label(main_frame, text="Система отслеживания рабочего времени", font=('Arial', 12))
        subtitle_label.pack(pady=5)
        
        # Рамка для входа
        login_frame = ttk.LabelFrame(main_frame, text="Вход в систему", padding="20")
        login_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        # Поля входа
        ttk.Label(login_frame, text="Email:", font=('Arial', 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.login_email = ttk.Entry(login_frame, width=30, font=('Arial', 10))
        self.login_email.grid(row=0, column=1, pady=5, padx=10)
        
        ttk.Label(login_frame, text="Пароль:", font=('Arial', 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.login_password = ttk.Entry(login_frame, width=30, show="*", font=('Arial', 10))
        self.login_password.grid(row=1, column=1, pady=5, padx=10)
        
        # Кнопки
        button_frame = ttk.Frame(login_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=20)
        
        login_btn = ttk.Button(button_frame, text="Вход", command=self.login, width=15)
        login_btn.pack(side=tk.LEFT, padx=5)
        
        register_btn = ttk.Button(button_frame, text="Регистрация", command=self.show_register_screen, width=15)
        register_btn.pack(side=tk.LEFT, padx=5)
        
        # Привязываем Enter
        self.login_email.bind('<Return>', lambda e: self.login())
        self.login_password.bind('<Return>', lambda e: self.login())
        
        # Фокус на поле email
        self.login_email.focus()
        
    def show_register_screen(self):
        """Показывает экран регистрации"""
        self.clear_window()
        
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        title_label = ttk.Label(main_frame, text="Регистрация нового сотрудника", font=('Arial', 20, 'bold'))
        title_label.pack(pady=10)
        
        frame = ttk.LabelFrame(main_frame, text="Заполните все поля", padding="20")
        frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Поле Имя
        ttk.Label(frame, text="Имя:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=10)
        self.reg_name = ttk.Entry(frame, width=30, font=('Arial', 10))
        self.reg_name.grid(row=0, column=1, pady=10, padx=10)
        
        # Поле Email
        ttk.Label(frame, text="Email:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=10)
        self.reg_email = ttk.Entry(frame, width=30, font=('Arial', 10))
        self.reg_email.grid(row=1, column=1, pady=10, padx=10)
        
        # Поле Пароль
        ttk.Label(frame, text="Пароль:", font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky=tk.W, pady=10)
        self.reg_password = ttk.Entry(frame, width=30, show="*", font=('Arial', 10))
        self.reg_password.grid(row=2, column=1, pady=10, padx=10)
        
        # Поле Подтверждение пароля
        ttk.Label(frame, text="Подтвердите пароль:", font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky=tk.W, pady=10)
        self.reg_confirm = ttk.Entry(frame, width=30, show="*", font=('Arial', 10))
        self.reg_confirm.grid(row=3, column=1, pady=10, padx=10)
        
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=20)
        
        register_btn = ttk.Button(button_frame, text="Зарегистрироваться", command=self.register, width=20)
        register_btn.pack(side=tk.LEFT, padx=5)
        
        back_btn = ttk.Button(button_frame, text="Назад", command=self.show_login_screen, width=15)
        back_btn.pack(side=tk.LEFT, padx=5)
        
        # Привязываем Enter
        self.reg_name.bind('<Return>', lambda e: self.register())
        self.reg_email.bind('<Return>', lambda e: self.register())
        self.reg_password.bind('<Return>', lambda e: self.register())
        self.reg_confirm.bind('<Return>', lambda e: self.register())
        
        self.reg_name.focus()
        
    def login(self):
        """Обрабатывает вход пользователя"""
        email = self.login_email.get().strip()
        password = self.login_password.get()
        
        if not email or not password:
            messagebox.showerror("Ошибка", "Заполните все поля!")
            return
            
        try:
            employee = authenticate(email, password)
            if employee:
                self.current_employee = employee
                messagebox.showinfo("Успех", f"Добро пожаловать, {employee.name}!")
                self.show_employee_menu()
            else:
                messagebox.showerror("Ошибка", "Неверные учетные данные!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при входе: {str(e)}")
            
    def register(self):
        """Обрабатывает регистрацию пользователя"""
        name = self.reg_name.get().strip()
        email = self.reg_email.get().strip()
        password = self.reg_password.get()
        confirm = self.reg_confirm.get()
        
        if not all([name, email, password, confirm]):
            messagebox.showerror("Ошибка", "Заполните все поля!")
            return
            
        if password != confirm:
            messagebox.showerror("Ошибка", "Пароли не совпадают!")
            return
            
        if len(password) < 4:
            messagebox.showerror("Ошибка", "Пароль должен быть минимум 4 символа!")
            return
            
        if '@' not in email or '.' not in email:
            messagebox.showerror("Ошибка", "Введите корректный Email!")
            return
            
        try:
            employee = register_employee(name, email, password)
            if employee:
                messagebox.showinfo("Успех", f"Регистрация успешна!\nВаш ID: {employee.employee_id}")
                self.show_login_screen()
            else:
                messagebox.showerror("Ошибка", "Email уже существует!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при регистрации: {str(e)}")
            
    def show_employee_menu(self):
        """Показывает главное меню сотрудника"""
        self.clear_window()
        
        # Верхняя панель
        top_frame = ttk.Frame(self.root)
        top_frame.pack(fill=tk.X, padx=10, pady=5)
        
        user_info = ttk.Label(top_frame, text=f"👤 {self.current_employee.name} (ID: {self.current_employee.employee_id})", 
                               font=('Arial', 12, 'bold'))
        user_info.pack(side=tk.LEFT)
        
        logout_btn = ttk.Button(top_frame, text="Выйти", command=self.logout)
        logout_btn.pack(side=tk.RIGHT)
        
        ttk.Separator(self.root, orient='horizontal').pack(fill=tk.X, padx=10, pady=5)
        
        # Карточка статуса
        status_frame = ttk.LabelFrame(self.root, text="Текущий статус", padding="15")
        status_frame.pack(pady=10, padx=20, fill=tk.X)
        
        self.status_label = ttk.Label(status_frame, text="", font=('Arial', 16, 'bold'))
        self.status_label.pack()
        
        self.duration_label = ttk.Label(status_frame, text="", font=('Arial', 12))
        self.duration_label.pack(pady=5)
        
        # Кнопки
        actions_frame = ttk.Frame(self.root)
        actions_frame.pack(pady=20)
        
        self.check_in_btn = ttk.Button(actions_frame, text="✅ Отметить вход", command=self.do_check_in, width=20)
        self.check_in_btn.pack(side=tk.LEFT, padx=10)
        
        self.check_out_btn = ttk.Button(actions_frame, text="❌ Отметить выход", command=self.do_check_out, width=20)
        self.check_out_btn.pack(side=tk.LEFT, padx=10)
        
        # Отчеты
        reports_frame = ttk.LabelFrame(self.root, text="Отчеты", padding="10")
        reports_frame.pack(pady=10, padx=20, fill=tk.X)
        
        my_report_btn = ttk.Button(reports_frame, text="📊 Мой отчет", command=self.show_report, width=25)
        my_report_btn.pack(pady=5)
        
        online_btn = ttk.Button(reports_frame, text="🟢 Онлайн сотрудники", command=self.show_online, width=25)
        online_btn.pack(pady=5)
        
        # Обновляем статус
        self.update_status_display()
        self.start_status_updates()
        
    def update_status_display(self):
        """Обновляет отображение статуса"""
        if not self.current_employee:
            return
            
        try:
            status = get_current_status(self.current_employee.employee_id)
            session_duration = get_session_duration(self.current_employee.employee_id)
            
            status_text = "✅ НА РАБОТЕ" if status == 'checked_in' else "❌ НЕ НА РАБОТЕ"
            if status is None:
                status_text = "❓ НЕИЗВЕСТНО"
                
            self.status_label.config(text=status_text)
            
            duration_str = format_duration(session_duration) if session_duration else "0 минут"
            self.duration_label.config(text=f"Время в сессии: {duration_str}")
        except Exception as e:
            print(f"Ошибка обновления статуса: {e}")
            
    def start_status_updates(self):
        """Запускает периодическое обновление статуса"""
        def update():
            if self.current_employee:
                self.update_status_display()
                self.root.after(1000, update)  # Обновляем каждую секунду
        
        update()
        
    def do_check_in(self):
        """Отмечает вход"""
        if not self.current_employee:
            return
            
        try:
            entry = check_in(self.current_employee.employee_id)
            if entry:
                messagebox.showinfo("Успех", f"Вход отмечен в {format_datetime(entry.check_in)}")
                self.update_status_display()
            else:
                messagebox.showwarning("Внимание", "Вы уже отметили вход!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка: {str(e)}")
            
    def do_check_out(self):
        """Отмечает выход"""
        if not self.current_employee:
            return
            
        try:
            entry = check_out(self.current_employee.employee_id)
            if entry:
                messagebox.showinfo("Успех", f"Выход отмечен в {format_datetime(entry.check_out)}")
                self.update_status_display()
            else:
                messagebox.showwarning("Внимание", "Сначала нужно отметить вход!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка: {str(e)}")
            
    def show_report(self):
        """Показывает отчет"""
        if not self.current_employee:
            return
            
        try:
            report = generate_employee_report(self.current_employee.employee_id)
            if report:
                report_window = tk.Toplevel(self.root)
                report_window.title("Мой отчет")
                report_window.geometry("600x400")
                
                text_widget = tk.Text(report_window, wrap=tk.WORD, font=('Courier', 10))
                text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
                
                scrollbar = ttk.Scrollbar(text_widget)
                scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
                text_widget.config(yscrollcommand=scrollbar.set)
                scrollbar.config(command=text_widget.yview)
                
                report_text = f"Сотрудник: {report['employee'].name}\n"
                report_text += f"Общее время: {format_duration(report['total_time'])}\n"
                report_text += "=" * 50 + "\n\n"
                report_text += "Записи времени:\n\n"
                
                for entry in report['time_entries']:
                    check_in_str = format_datetime(entry.check_in)
                    check_out_str = format_datetime(entry.check_out) if entry.check_out else "Не закрыт"
                    duration_str = format_duration(entry.duration())
                    report_text += f"  {check_in_str} - {check_out_str} ({duration_str})\n"
                    
                text_widget.insert('1.0', report_text)
                text_widget.config(state=tk.DISABLED)
            else:
                messagebox.showinfo("Информация", "Нет данных для отчета")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при формировании отчета: {str(e)}")
            
    def show_online(self):
        """Показывает онлайн сотрудников"""
        try:
            online_employees = get_online_employees()
            if online_employees:
                online_window = tk.Toplevel(self.root)
                online_window.title("Онлайн сотрудники")
                online_window.geometry("400x300")
                
                listbox = tk.Listbox(online_window, font=('Arial', 12))
                listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
                
                for emp in online_employees:
                    listbox.insert(tk.END, f"🟢 {emp.name} (ID: {emp.employee_id})")
            else:
                messagebox.showinfo("Информация", "Нет сотрудников в сети")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка: {str(e)}")
            
    def logout(self):
        """Выход из системы"""
        self.current_employee = None
        self.show_login_screen()


def main():
    root = tk.Tk()
    app = EmployeeTrackerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
