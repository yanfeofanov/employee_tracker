# Employee_Tracker.py - Премиальная версия с единым стилем кнопок
import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime
from auth import authenticate, register_employee
from time_tracker import check_in, check_out, get_current_status, get_session_duration
from reports import generate_employee_report, get_online_employees
from utils import format_duration, format_datetime

# Настройка темы
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ModernColors:
    """Современная цветовая схема"""
    PRIMARY = "#6366F1"
    PRIMARY_DARK = "#4F46E5"
    PRIMARY_LIGHT = "#818CF8"
    SUCCESS = "#10B981"
    WARNING = "#F59E0B"
    DANGER = "#EF4444"
    INFO = "#3B82F6"
    PURPLE = "#8B5CF6"
    PINK = "#EC4899"
    
    BG_PRIMARY = "#0F0F1A"
    BG_SECONDARY = "#1A1A2E"
    BG_CARD = "#1E1E32"
    BG_SURFACE = "#252540"
    
    TEXT_PRIMARY = "#FFFFFF"
    TEXT_SECONDARY = "#A0A0B0"
    TEXT_TERTIARY = "#6B6B80"
    
    BORDER = "#2D2D45"

class PremiumEmployeeTracker:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Employee Tracker Pro")
        
        # Настройка окна
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{int(screen_width * 0.85)}x{int(screen_height * 0.8)}")
        self.root.minsize(1200, 700)
        self.root.configure(fg_color=ModernColors.BG_PRIMARY)
        
        # Переменные
        self.current_employee = None
        self.status_update_id = None
        self.login_show_password_var = ctk.BooleanVar(value=False)
        
        # Показываем экран авторизации
        self.show_auth_screen()
    
    def clear_window(self):
        """Очистка окна"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def get_total_employees(self):
        try:
            from database import db
            employees = db.get_all_employees()
            # Фильтруем битые записи
            valid_employees = [e for e in employees if e.name and e.name.isprintable()]
            return len(valid_employees)
        except:
            return 0
    
    def show_auth_screen(self):
        """Экран авторизации"""
        self.clear_window()
        
        # Основной контейнер
        main_container = ctk.CTkFrame(self.root, fg_color="transparent")
        main_container.pack(expand=True, fill="both", padx=80, pady=60)
        
        # Левая часть - информация
        left_panel = ctk.CTkFrame(main_container, fg_color="transparent")
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 40))
        
        # Логотип
        logo_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        logo_frame.pack(anchor="w", pady=(0, 40))
        
        logo_bg = ctk.CTkFrame(logo_frame, width=60, height=60, corner_radius=15, fg_color=ModernColors.PRIMARY)
        logo_bg.pack(side="left")
        logo_bg.pack_propagate(False)
        ctk.CTkLabel(logo_bg, text="ET", font=ctk.CTkFont(size=28, weight="bold")).pack(expand=True)
        
        ctk.CTkLabel(logo_frame, text="Employee Tracker Pro", font=ctk.CTkFont(size=28, weight="bold")).pack(side="left", padx=(15, 0))
        
        # Заголовок
        ctk.CTkLabel(
            left_panel,
            text="Умный учет\nрабочего времени",
            font=ctk.CTkFont(size=48, weight="bold"),
            text_color=ModernColors.TEXT_PRIMARY
        ).pack(anchor="w", pady=(20, 15))
        
        ctk.CTkLabel(
            left_panel,
            text="Современная платформа для отслеживания эффективности работы\nсотрудников с расширенной аналитикой и отчетами",
            font=ctk.CTkFont(size=14),
            text_color=ModernColors.TEXT_SECONDARY
        ).pack(anchor="w", pady=(0, 50))
        
        # Статистика
        stats_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        stats_frame.pack(anchor="w", fill="x")
        
        total_emp = self.get_total_employees()
        stats = [
            (str(total_emp), "Всего сотрудников"),
            ("24/7", "Мониторинг"),
            ("100%", "Безопасность")
        ]
        
        for value, label in stats:
            card = ctk.CTkFrame(stats_frame, width=140, height=90, corner_radius=12, fg_color=ModernColors.BG_CARD)
            card.pack(side="left", padx=(0, 15))
            card.pack_propagate(False)
            
            ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=28, weight="bold"), text_color=ModernColors.PRIMARY).pack(pady=(15, 5))
            ctk.CTkLabel(card, text=label, font=ctk.CTkFont(size=12), text_color=ModernColors.TEXT_TERTIARY).pack()
        
        # Правая часть - форма
        right_panel = ctk.CTkFrame(main_container, width=450, height=650, corner_radius=24, fg_color=ModernColors.BG_SECONDARY)
        right_panel.pack(side="right")
        right_panel.pack_propagate(False)
        
        # Заголовок формы
        ctk.CTkLabel(right_panel, text="Добро пожаловать", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=(40, 10))
        ctk.CTkLabel(right_panel, text="Войдите или создайте аккаунт", font=ctk.CTkFont(size=13), text_color=ModernColors.TEXT_SECONDARY).pack(pady=(0, 30))
        
        # Кнопки выбора
        buttons_frame = ctk.CTkFrame(right_panel, fg_color="transparent")
        buttons_frame.pack(padx=30, fill="x")
        
        self.login_btn = ctk.CTkButton(
            buttons_frame,
            text="Вход",
            command=lambda: self.switch_form("login"),
            corner_radius=10,
            height=45,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color=ModernColors.PRIMARY,
            hover_color=ModernColors.PRIMARY_DARK
        )
        self.login_btn.pack(side="left", expand=True, fill="x", padx=(0, 5))
        
        self.register_btn = ctk.CTkButton(
            buttons_frame,
            text="Регистрация",
            command=lambda: self.switch_form("register"),
            corner_radius=10,
            height=45,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color=ModernColors.BG_SURFACE,
            hover_color=ModernColors.PRIMARY
        )
        self.register_btn.pack(side="left", expand=True, fill="x", padx=(5, 0))
        
        # Контейнер для форм
        self.forms_container = ctk.CTkFrame(right_panel, fg_color="transparent")
        self.forms_container.pack(expand=True, fill="both", padx=30, pady=20)
        
        # Создаем формы
        self.create_login_form()
        self.create_register_form()
        
        # Показываем форму входа
        self.switch_form("login")
    
    def switch_form(self, form_type):
        """Переключение между формами"""
        if form_type == "login":
            self.login_btn.configure(fg_color=ModernColors.PRIMARY)
            self.register_btn.configure(fg_color=ModernColors.BG_SURFACE)
            if hasattr(self, 'register_form'):
                self.register_form.pack_forget()
            if hasattr(self, 'login_form'):
                self.login_form.pack(fill="both", expand=True)
        else:
            self.login_btn.configure(fg_color=ModernColors.BG_SURFACE)
            self.register_btn.configure(fg_color=ModernColors.PRIMARY)
            if hasattr(self, 'login_form'):
                self.login_form.pack_forget()
            if hasattr(self, 'register_form'):
                self.register_form.pack(fill="both", expand=True)
    
    def create_login_form(self):
        """Создание формы входа"""
        self.login_form = ctk.CTkFrame(self.forms_container, fg_color="transparent")
        
        # Email
        ctk.CTkLabel(self.login_form, text="Email", font=ctk.CTkFont(size=13), text_color=ModernColors.TEXT_SECONDARY).pack(anchor="w", pady=(0, 5))
        self.login_email = ctk.CTkEntry(
            self.login_form,
            placeholder_text="ivan@company.com",
            height=45,
            font=ctk.CTkFont(size=14),
            corner_radius=10,
            border_color=ModernColors.BORDER,
            fg_color=ModernColors.BG_SURFACE
        )
        self.login_email.pack(fill="x", pady=(0, 20))
        
        # Пароль
        ctk.CTkLabel(self.login_form, text="Пароль", font=ctk.CTkFont(size=13), text_color=ModernColors.TEXT_SECONDARY).pack(anchor="w", pady=(0, 5))
        self.login_password = ctk.CTkEntry(
            self.login_form,
            placeholder_text="••••••••",
            height=45,
            font=ctk.CTkFont(size=14),
            show="•",
            corner_radius=10,
            border_color=ModernColors.BORDER,
            fg_color=ModernColors.BG_SURFACE
        )
        self.login_password.pack(fill="x", pady=(0, 15))
        
        # Показать пароль
        show_check = ctk.CTkCheckBox(
            self.login_form,
            text="Показать пароль",
            variable=self.login_show_password_var,
            command=self.toggle_login_password,
            fg_color=ModernColors.PRIMARY
        )
        show_check.pack(anchor="w", pady=(0, 30))
        
        # Кнопка входа
        login_btn = ctk.CTkButton(
            self.login_form,
            text="Войти в систему",
            command=self.do_login,
            corner_radius=10,
            height=48,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color=ModernColors.PRIMARY,
            hover_color=ModernColors.PRIMARY_DARK
        )
        login_btn.pack(fill="x", pady=(0, 10))
    
    def create_register_form(self):
        """Создание формы регистрации"""
        self.register_form = ctk.CTkScrollableFrame(self.forms_container, fg_color="transparent")
        
        # Имя
        ctk.CTkLabel(self.register_form, text="Полное имя", font=ctk.CTkFont(size=13), text_color=ModernColors.TEXT_SECONDARY).pack(anchor="w", pady=(0, 5))
        self.reg_name = ctk.CTkEntry(
            self.register_form,
            placeholder_text="Иван Иванов",
            height=45,
            font=ctk.CTkFont(size=14),
            corner_radius=10,
            border_color=ModernColors.BORDER,
            fg_color=ModernColors.BG_SURFACE
        )
        self.reg_name.pack(fill="x", pady=(0, 20))
        
        # Email
        ctk.CTkLabel(self.register_form, text="Email", font=ctk.CTkFont(size=13), text_color=ModernColors.TEXT_SECONDARY).pack(anchor="w", pady=(0, 5))
        self.reg_email = ctk.CTkEntry(
            self.register_form,
            placeholder_text="ivan@company.com",
            height=45,
            font=ctk.CTkFont(size=14),
            corner_radius=10,
            border_color=ModernColors.BORDER,
            fg_color=ModernColors.BG_SURFACE
        )
        self.reg_email.pack(fill="x", pady=(0, 20))
        
        # Пароль
        ctk.CTkLabel(self.register_form, text="Пароль", font=ctk.CTkFont(size=13), text_color=ModernColors.TEXT_SECONDARY).pack(anchor="w", pady=(0, 5))
        self.reg_password = ctk.CTkEntry(
            self.register_form,
            placeholder_text="Минимум 3 символа",
            height=45,
            font=ctk.CTkFont(size=14),
            show="•",
            corner_radius=10,
            border_color=ModernColors.BORDER,
            fg_color=ModernColors.BG_SURFACE
        )
        self.reg_password.pack(fill="x", pady=(0, 20))
        
        # Подтверждение пароля
        ctk.CTkLabel(self.register_form, text="Подтверждение пароля", font=ctk.CTkFont(size=13), text_color=ModernColors.TEXT_SECONDARY).pack(anchor="w", pady=(0, 5))
        self.reg_confirm = ctk.CTkEntry(
            self.register_form,
            placeholder_text="Повторите пароль",
            height=45,
            font=ctk.CTkFont(size=14),
            show="•",
            corner_radius=10,
            border_color=ModernColors.BORDER,
            fg_color=ModernColors.BG_SURFACE
        )
        self.reg_confirm.pack(fill="x", pady=(0, 30))
        
        # Кнопка регистрации
        register_btn = ctk.CTkButton(
            self.register_form,
            text="Создать аккаунт",
            command=self.do_register,
            corner_radius=10,
            height=48,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color=ModernColors.SUCCESS,
            hover_color="#059669"
        )
        register_btn.pack(fill="x")
    
    def toggle_login_password(self):
        """Показать/скрыть пароль входа"""
        if self.login_show_password_var.get():
            self.login_password.configure(show="")
        else:
            self.login_password.configure(show="•")
    
    def do_login(self):
        """Обработка входа"""
        email = self.login_email.get().strip()
        password = self.login_password.get()
        
        if not email or not password:
            messagebox.showerror("Ошибка", "Пожалуйста, заполните все поля")
            return
        
        # Проверка формата email
        if '@' not in email or '.' not in email:
            messagebox.showerror("Ошибка", "Введите корректный email адрес")
            return
        
        employee = authenticate(email, password)
        if employee:
            self.current_employee = employee
            self.show_main_dashboard()
        else:
            messagebox.showerror("Ошибка", "Неверный email или пароль\n\nПроверьте правильность ввода данных")
    
    def do_register(self):
        """Обработка регистрации"""
        name = self.reg_name.get().strip()
        email = self.reg_email.get().strip()
        password = self.reg_password.get()
        confirm = self.reg_confirm.get()
        
        # Валидация полей
        if not name or not email or not password:
            messagebox.showerror("Ошибка", "Пожалуйста, заполните все поля")
            return
        
        if len(name) < 2:
            messagebox.showerror("Ошибка", "Имя должно содержать минимум 2 символа")
            return
        
        if '@' not in email or '.' not in email:
            messagebox.showerror("Ошибка", "Введите корректный email адрес\nПример: name@domain.com")
            return
        
        if len(password) < 3:
            messagebox.showerror("Ошибка", "Пароль должен содержать минимум 3 символа")
            return
        
        if password != confirm:
            messagebox.showerror("Ошибка", "Пароли не совпадают")
            return
        
        # Пробуем зарегистрировать
        try:
            employee = register_employee(name, email, password)
            if employee:
                messagebox.showinfo("Успех!", f"Аккаунт успешно создан!\n\nВаш ID: {employee.employee_id}\n\nТеперь вы можете войти в систему")
                # Очищаем поля
                self.reg_name.delete(0, 'end')
                self.reg_email.delete(0, 'end')
                self.reg_password.delete(0, 'end')
                self.reg_confirm.delete(0, 'end')
                # Переключаемся на форму входа
                self.switch_form("login")
                # Очищаем поля входа
                self.login_email.delete(0, 'end')
                self.login_password.delete(0, 'end')
            else:
                # Проверяем, существует ли уже такой email
                from database import db
                email_exists = False
                for emp in db.get_all_employees():
                    if emp.email and emp.email == email:
                        email_exists = True
                        break
                
                if email_exists:
                    messagebox.showerror("Ошибка", f"Пользователь с email '{email}' уже существует\n\nПожалуйста, используйте другой email или войдите в систему")
                else:
                    messagebox.showerror("Ошибка", "Не удалось создать аккаунт\nПроверьте правильность введенных данных")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка при регистрации:\n{str(e)}")
    
    def show_main_dashboard(self):
        """Главная панель управления"""
        self.clear_window()
        
        # Верхняя панель
        top_bar = ctk.CTkFrame(self.root, height=70, corner_radius=0, fg_color=ModernColors.BG_SECONDARY)
        top_bar.pack(fill="x")
        top_bar.pack_propagate(False)
        
        # Логотип
        logo_frame = ctk.CTkFrame(top_bar, fg_color="transparent")
        logo_frame.pack(side="left", padx=(30, 0))
        
        logo_bg = ctk.CTkFrame(logo_frame, width=40, height=40, corner_radius=10, fg_color=ModernColors.PRIMARY)
        logo_bg.pack(side="left")
        logo_bg.pack_propagate(False)
        ctk.CTkLabel(logo_bg, text="ET", font=ctk.CTkFont(size=18, weight="bold")).pack(expand=True)
        
        ctk.CTkLabel(logo_frame, text="Employee Tracker Pro", font=ctk.CTkFont(size=18, weight="bold")).pack(side="left", padx=(12, 0))
        
        # Информация о пользователе
        user_frame = ctk.CTkFrame(top_bar, fg_color="transparent")
        user_frame.pack(side="right", padx=30)
        
        # Аватар
        avatar = ctk.CTkFrame(user_frame, width=40, height=40, corner_radius=20, fg_color=ModernColors.PRIMARY)
        avatar.pack(side="left", padx=(0, 12))
        avatar.pack_propagate(False)
        ctk.CTkLabel(avatar, text=self.current_employee.name[0].upper(), font=ctk.CTkFont(size=18, weight="bold")).pack(expand=True)
        
        # Имя и ID
        info_frame = ctk.CTkFrame(user_frame, fg_color="transparent")
        info_frame.pack(side="left")
        ctk.CTkLabel(info_frame, text=self.current_employee.name, font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="e")
        ctk.CTkLabel(info_frame, text=f"ID: {self.current_employee.employee_id[:8]}...", font=ctk.CTkFont(size=11), text_color=ModernColors.TEXT_TERTIARY).pack(anchor="e")
        
        # Основной контент
        content = ctk.CTkFrame(self.root, fg_color="transparent")
        content.pack(expand=True, fill="both", padx=40, pady=30)
        
        # Статус бар
        status_bar = ctk.CTkFrame(content, height=70, corner_radius=12, fg_color=ModernColors.BG_CARD)
        status_bar.pack(fill="x", pady=(0, 30))
        status_bar.pack_propagate(False)
        
        self.status_label = ctk.CTkLabel(status_bar, text="Статус: Загрузка...", font=ctk.CTkFont(size=15, weight="bold"))
        self.status_label.pack(side="left", padx=25)
        
        self.duration_label = ctk.CTkLabel(status_bar, text="⏱ Время в сессии: 00:00:00", font=ctk.CTkFont(size=14), text_color=ModernColors.TEXT_SECONDARY)
        self.duration_label.pack(side="right", padx=25)
        
        # Сетка для кнопок
        buttons_grid = ctk.CTkFrame(content, fg_color="transparent")
        buttons_grid.pack(expand=True, fill="both")
        
        # Настройка сетки 2x2
        for i in range(2):
            buttons_grid.grid_rowconfigure(i, weight=1)
            buttons_grid.grid_columnconfigure(i, weight=1)
        
        # Создаем кнопки
        buttons_data = [
            ("✅", "Начать работу", self.do_check_in, ModernColors.SUCCESS),
            ("❌", "Завершить работу", self.do_check_out, ModernColors.DANGER),
            ("📊", "Мой отчет", self.show_report, ModernColors.PRIMARY),
            ("👥", "Онлайн сотрудники", self.show_online, ModernColors.PURPLE)
        ]
        
        for i, (icon, text, command, color) in enumerate(buttons_data):
            row, col = i // 2, i % 2
            
            # Создаем карточку кнопки
            card = ctk.CTkFrame(buttons_grid, corner_radius=20, fg_color=ModernColors.BG_CARD, border_width=1, border_color=ModernColors.BORDER)
            card.grid(row=row, column=col, padx=15, pady=15, sticky="nsew")
            
            # Контейнер для иконки
            icon_container = ctk.CTkFrame(card, width=70, height=70, corner_radius=35, fg_color=color)
            icon_container.pack(pady=(35, 20))
            icon_container.pack_propagate(False)
            
            # Иконка
            icon_label = ctk.CTkLabel(icon_container, text=icon, font=ctk.CTkFont(size=36))
            icon_label.pack(expand=True)
            
            # Текст
            text_label = ctk.CTkLabel(
                card,
                text=text,
                font=ctk.CTkFont(size=17, weight="bold"),
                text_color=ModernColors.TEXT_PRIMARY
            )
            text_label.pack(pady=(0, 30))
            
            # Привязываем события
            card.bind("<Button-1>", lambda e, cmd=command: cmd())
            icon_container.bind("<Button-1>", lambda e, cmd=command: cmd())
            icon_label.bind("<Button-1>", lambda e, cmd=command: cmd())
            text_label.bind("<Button-1>", lambda e, cmd=command: cmd())
        
        # Кнопка выхода
        logout_btn = ctk.CTkButton(
            content,
            text="🚪 Выйти из аккаунта",
            height=45,
            corner_radius=10,
            fg_color="transparent",
            border_width=1,
            border_color=ModernColors.BORDER,
            hover_color=ModernColors.BG_SURFACE,
            font=ctk.CTkFont(size=14),
            command=self.logout
        )
        logout_btn.pack(pady=(20, 0), fill="x")
        
        # Запускаем обновление статуса
        self.update_status()
    
    def update_status(self):
        """Обновление статуса в реальном времени"""
        if self.current_employee:
            try:
                status = get_current_status(self.current_employee.employee_id)
                duration = get_session_duration(self.current_employee.employee_id)
                duration_str = format_duration(duration) if duration else "00:00:00"
                
                if status == "В сети":
                    self.status_label.configure(text=f"🟢 Статус: {status} • Активен", text_color=ModernColors.SUCCESS)
                else:
                    self.status_label.configure(text=f"⚫ Статус: {status}", text_color=ModernColors.TEXT_TERTIARY)
                
                self.duration_label.configure(text=f"⏱ Время в сессии: {duration_str}")
            except Exception as e:
                print(f"Error updating status: {e}")
            
            self.status_update_id = self.root.after(1000, self.update_status)
    
    def do_check_in(self):
        """Отметка входа"""
        if self.current_employee:
            entry = check_in(self.current_employee.employee_id)
            if entry:
                messagebox.showinfo(
                    "Успех!",
                    f"✅ Рабочий день начат\n\nВремя: {format_datetime(entry.check_in)}\n\nХорошего рабочего дня, {self.current_employee.name}!"
                )
            else:
                messagebox.showwarning("Внимание", "Вы уже отметили начало рабочего дня!")
    
    def do_check_out(self):
        """Отметка выхода"""
        if self.current_employee:
            entry = check_out(self.current_employee.employee_id)
            if entry:
                dur = entry.duration()
                if dur:
                    hours = dur.total_seconds() / 3600
                    messagebox.showinfo(
                        "Успех!",
                        f"✅ Рабочий день завершен\n\nОтработано: {format_duration(dur)} ({hours:.1f} ч)\n\nДо свидания, {self.current_employee.name}!"
                    )
                else:
                    messagebox.showinfo("Успех", "Рабочий день завершен")
            else:
                messagebox.showwarning("Внимание", "Сначала отметьте начало рабочего дня!")
    
    def show_report(self):
        """Показ отчета"""
        if not self.current_employee:
            return
        
        report = generate_employee_report(self.current_employee.employee_id)
        if not report or not report['time_entries']:
            messagebox.showinfo("Информация", "У вас пока нет записей о работе")
            return
        
        # Создаем окно отчета
        report_window = ctk.CTkToplevel(self.root)
        report_window.title(f"Отчет - {report['employee'].name}")
        report_window.geometry("900x600")
        report_window.configure(fg_color=ModernColors.BG_PRIMARY)
        
        # Заголовок
        header = ctk.CTkFrame(report_window, height=100, corner_radius=0, fg_color=ModernColors.BG_SECONDARY)
        header.pack(fill="x")
        
        ctk.CTkLabel(header, text="Отчет о работе", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=(20, 5))
        ctk.CTkLabel(header, text=report['employee'].name, font=ctk.CTkFont(size=14), text_color=ModernColors.TEXT_SECONDARY).pack()
        
        # Статистика
        stats_frame = ctk.CTkFrame(report_window, height=80, corner_radius=12, fg_color=ModernColors.BG_CARD)
        stats_frame.pack(fill="x", padx=30, pady=20)
        
        total_hours = report['total_time'].total_seconds() / 3600 if report['total_time'] else 0
        
        stats = [
            (f"{total_hours:.1f}", "Всего часов"),
            (len(report['time_entries']), "Рабочих дней"),
            (f"{total_hours/len(report['time_entries']):.1f}" if report['time_entries'] else "0", "Среднее в день")
        ]
        
        for value, label in stats:
            stat_item = ctk.CTkFrame(stats_frame, fg_color="transparent")
            stat_item.pack(side="left", expand=True)
            ctk.CTkLabel(stat_item, text=str(value), font=ctk.CTkFont(size=24, weight="bold"), text_color=ModernColors.PRIMARY).pack()
            ctk.CTkLabel(stat_item, text=label, font=ctk.CTkFont(size=11), text_color=ModernColors.TEXT_TERTIARY).pack()
        
        # Таблица записей
        scroll_frame = ctk.CTkScrollableFrame(report_window, fg_color="transparent")
        scroll_frame.pack(expand=True, fill="both", padx=30, pady=(0, 30))
        
        # Заголовки таблицы
        headers_frame = ctk.CTkFrame(scroll_frame, height=40, corner_radius=8, fg_color=ModernColors.PRIMARY)
        headers_frame.pack(fill="x", pady=(0, 10))
        headers_frame.pack_propagate(False)
        
        headers = ["№", "Дата", "Время входа", "Время выхода", "Длительность"]
        
        for header in headers:
            ctk.CTkLabel(headers_frame, text=header, font=ctk.CTkFont(size=12, weight="bold"), padx=20).pack(side="left", expand=True)
        
        # Данные
        for i, entry in enumerate(report['time_entries'], 1):
            row = ctk.CTkFrame(scroll_frame, height=35, corner_radius=6)
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)
            
            if i % 2 == 0:
                row.configure(fg_color=ModernColors.BG_SURFACE)
            
            ctk.CTkLabel(row, text=str(i), width=50).pack(side="left", padx=10)
            ctk.CTkLabel(row, text=entry.check_in.strftime("%d.%m.%Y"), width=120).pack(side="left", padx=10)
            ctk.CTkLabel(row, text=entry.check_in.strftime("%H:%M:%S"), width=150).pack(side="left", padx=10)
            
            if entry.check_out:
                ctk.CTkLabel(row, text=entry.check_out.strftime("%H:%M:%S"), width=150).pack(side="left", padx=10)
                duration = format_duration(entry.duration())
                ctk.CTkLabel(row, text=duration, width=150, text_color=ModernColors.SUCCESS, font=ctk.CTkFont(size=12, weight="bold")).pack(side="left", padx=10)
            else:
                ctk.CTkLabel(row, text="В работе", width=150, text_color=ModernColors.WARNING).pack(side="left", padx=10)
                ctk.CTkLabel(row, text="—", width=150).pack(side="left", padx=10)
    
    def show_online(self):
        """Показ онлайн сотрудников"""
        online = get_online_employees()
        
        if not online:
            messagebox.showinfo("Информация", "Сейчас нет сотрудников в сети")
            return
        
        # Создаем окно
        online_window = ctk.CTkToplevel(self.root)
        online_window.title("Сотрудники в сети")
        online_window.geometry("500x500")
        online_window.configure(fg_color=ModernColors.BG_PRIMARY)
        
        # Заголовок
        header = ctk.CTkFrame(online_window, height=80, corner_radius=0, fg_color=ModernColors.BG_SECONDARY)
        header.pack(fill="x")
        
        ctk.CTkLabel(header, text="Сотрудники в сети", font=ctk.CTkFont(size=22, weight="bold")).pack(pady=(20, 5))
        ctk.CTkLabel(header, text=f"Сейчас работает {len(online)} человек", font=ctk.CTkFont(size=13), text_color=ModernColors.SUCCESS).pack()
        
        # Список
        scroll = ctk.CTkScrollableFrame(online_window, fg_color="transparent")
        scroll.pack(expand=True, fill="both", padx=20, pady=20)
        
        for emp in online:
            # Карточка сотрудника
            card = ctk.CTkFrame(scroll, height=60, corner_radius=12, fg_color=ModernColors.BG_CARD)
            card.pack(fill="x", pady=5)
            card.pack_propagate(False)
            
            # Аватар
            avatar = ctk.CTkFrame(card, width=40, height=40, corner_radius=20, fg_color=ModernColors.SUCCESS)
            avatar.pack(side="left", padx=15, pady=10)
            avatar.pack_propagate(False)
            ctk.CTkLabel(avatar, text=emp.name[0].upper(), font=ctk.CTkFont(size=16, weight="bold")).pack(expand=True)
            
            # Информация
            info = ctk.CTkFrame(card, fg_color="transparent")
            info.pack(side="left", padx=(10, 0), fill="both", expand=True)
            
            ctk.CTkLabel(info, text=emp.name, font=ctk.CTkFont(size=14, weight="bold"), anchor="w").pack(anchor="w")
            ctk.CTkLabel(info, text=f"ID: {emp.employee_id[:8]}...", font=ctk.CTkFont(size=11), text_color=ModernColors.TEXT_TERTIARY, anchor="w").pack(anchor="w")
            
            # Статус
            status_badge = ctk.CTkFrame(card, corner_radius=15, fg_color=f"{ModernColors.SUCCESS}20")
            status_badge.pack(side="right", padx=15)
            ctk.CTkLabel(status_badge, text="🟢 В сети", font=ctk.CTkFont(size=12, weight="bold"), text_color=ModernColors.SUCCESS).pack(padx=12, pady=5)
    
    def logout(self):
        """Выход из аккаунта"""
        if self.status_update_id:
            self.root.after_cancel(self.status_update_id)
        self.current_employee = None
        self.show_auth_screen()
    
    def run(self):
        """Запуск приложения"""
        self.root.mainloop()

if __name__ == "__main__":
    app = PremiumEmployeeTracker()
    app.run()