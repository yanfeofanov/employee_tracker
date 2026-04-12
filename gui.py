# modern_gui.py - Современный графический интерфейс для Employee Tracker (фиолетовая тема)
import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime
from auth import authenticate, register_employee
from time_tracker import check_in, check_out, get_current_status, get_session_duration
from reports import generate_employee_report, get_online_employees
from utils import format_duration, format_datetime

# Настройка внешнего вида
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

class ModernEmployeeTracker:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Employee Tracker Pro")
        self.root.geometry("900x550")
        
        # Темно-фиолетовый фон
        self.root.configure(fg_color="#1a0033")
        
        self.current_employee = None
        self.status_update_id = None
        
        self.show_auth_screen()
    
    def center_window(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def get_total_employees_count(self):
        try:
            from database import db
            return len(db.get_all_employees())
        except:
            return 0
    
    def show_auth_screen(self):
        self.clear_window()
        
        # Главный контейнер
        main_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        main_frame.pack(expand=True, fill="both", padx=40, pady=40)
        
        # Заголовок
        title = ctk.CTkLabel(
            main_frame, 
            text="👋 Добро пожаловать в Employee Tracker", 
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(pady=(0, 30))
        
        # Подзаголовок
        subtitle = ctk.CTkLabel(
            main_frame,
            text="Профессиональная система учета рабочего времени",
            font=ctk.CTkFont(size=14),
            text_color="gray70"
        )
        subtitle.pack(pady=(0, 20))
        
        # Счетчик зарегистрированных сотрудников
        total_employees = self.get_total_employees_count()
        
        stats_frame = ctk.CTkFrame(main_frame, fg_color="#2a2a3e", corner_radius=15, border_width=1, border_color="#9C27B0")
        stats_frame.pack(pady=10)
        
        stats_icon = ctk.CTkLabel(
            stats_frame,
            text="👥",
            font=ctk.CTkFont(size=20)
        )
        stats_icon.pack(side="left", padx=(15, 5), pady=8)
        
        stats_label = ctk.CTkLabel(
            stats_frame,
            text=f"ЗАРЕГИСТРИРОВАНО СОТРУДНИКОВ: {total_employees}",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#9C27B0"
        )
        stats_label.pack(side="left", padx=(0, 15), pady=8)
        
        # Карточка с кнопками
        card = ctk.CTkFrame(main_frame, corner_radius=15, border_width=2)
        card.pack(pady=20, padx=100, fill="x")
        
        # Кнопки
        btn_login = ctk.CTkButton(
            card,
            text="🔐 Вход в систему",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            corner_radius=10,
            fg_color="#9C27B0",
            hover_color="#7B1FA2",
            command=self.show_login_form
        )
        btn_login.pack(pady=15, padx=40, fill="x")
        
        btn_register = ctk.CTkButton(
            card,
            text="📝 Регистрация нового сотрудника",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            corner_radius=10,
            fg_color="#9C27B0",
            hover_color="#7B1FA2",
            command=self.show_register_form
        )
        btn_register.pack(pady=15, padx=40, fill="x")
        
        btn_exit = ctk.CTkButton(
            card,
            text="❌ Выход",
            font=ctk.CTkFont(size=14),
            height=40,
            corner_radius=10,
            fg_color="transparent",
            border_width=2,
            border_color="#9C27B0",
            hover_color="#7B1FA2",
            command=self.root.quit
        )
        btn_exit.pack(pady=15, padx=40, fill="x")
    
    def show_login_form(self):
        self.clear_window()
        
        main_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        main_frame.pack(expand=True, fill="both", padx=40, pady=40)
        
        title = ctk.CTkLabel(
            main_frame,
            text="🔐 Вход в систему",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(pady=(0, 30))
        
        form_card = ctk.CTkFrame(main_frame, corner_radius=15)
        form_card.pack(pady=20, padx=150, fill="x")
        
        # Email
        email_label = ctk.CTkLabel(
            form_card,
            text="📧 Email",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        email_label.pack(anchor="w", padx=40, pady=(20, 5))
        
        self.email_entry = ctk.CTkEntry(
            form_card,
            placeholder_text="Введите ваш email",
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.email_entry.pack(padx=40, pady=(0, 20), fill="x")
        
        # Пароль
        password_label = ctk.CTkLabel(
            form_card,
            text="🔒 Пароль",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        password_label.pack(anchor="w", padx=40, pady=(0, 5))
        
        self.password_entry = ctk.CTkEntry(
            form_card,
            placeholder_text="Введите пароль",
            height=40,
            font=ctk.CTkFont(size=14),
            show="•"
        )
        self.password_entry.pack(padx=40, pady=(0, 20), fill="x")
        
        # Чекбокс
        self.show_password = ctk.CTkCheckBox(
            form_card,
            text="Показать пароль",
            command=self.toggle_password_visibility
        )
        self.show_password.pack(anchor="w", padx=40, pady=(0, 20))
        
        # Кнопки
        btn_frame = ctk.CTkFrame(form_card, fg_color="transparent")
        btn_frame.pack(pady=20, padx=40, fill="x")
        
        btn_login = ctk.CTkButton(
            btn_frame,
            text="Войти",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            corner_radius=8,
            fg_color="#9C27B0",
            hover_color="#7B1FA2",
            command=self.do_login
        )
        btn_login.pack(side="left", padx=(0, 10), expand=True, fill="x")
        
        btn_back = ctk.CTkButton(
            btn_frame,
            text="Назад",
            font=ctk.CTkFont(size=14),
            height=40,
            corner_radius=8,
            fg_color="transparent",
            border_width=2,
            border_color="#9C27B0",
            hover_color="#7B1FA2",
            command=self.show_auth_screen
        )
        btn_back.pack(side="right", padx=(10, 0), expand=True, fill="x")
        
        self.root.bind('<Return>', lambda e: self.do_login())
    
    def toggle_password_visibility(self):
        if self.show_password.get():
            self.password_entry.configure(show="")
        else:
            self.password_entry.configure(show="•")
    
    def do_login(self):
        email = self.email_entry.get().strip()
        password = self.password_entry.get()
        
        if not email or not password:
            messagebox.showerror("Ошибка", "Пожалуйста, заполните все поля!")
            return
        
        employee = authenticate(email, password)
        if employee:
            self.current_employee = employee
            messagebox.showinfo("Успех", f"✨ Добро пожаловать, {employee.name}!")
            self.show_employee_menu()
        else:
            messagebox.showerror("Ошибка", "❌ Неверный email или пароль!")
    
    def show_register_form(self):
        self.clear_window()
        
        main_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        main_frame.pack(expand=True, fill="both", padx=40, pady=40)
        
        title = ctk.CTkLabel(
            main_frame,
            text="📝 Регистрация нового сотрудника",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(pady=(0, 30))
        
        form_card = ctk.CTkFrame(main_frame, corner_radius=15)
        form_card.pack(pady=20, padx=150, fill="x")
        
        # Имя
        name_label = ctk.CTkLabel(
            form_card,
            text="👤 Имя",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        name_label.pack(anchor="w", padx=40, pady=(20, 5))
        
        self.reg_name_entry = ctk.CTkEntry(
            form_card,
            placeholder_text="Введите ваше полное имя",
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.reg_name_entry.pack(padx=40, pady=(0, 20), fill="x")
        
        # Email
        email_label = ctk.CTkLabel(
            form_card,
            text="📧 Email",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        email_label.pack(anchor="w", padx=40, pady=(0, 5))
        
        self.reg_email_entry = ctk.CTkEntry(
            form_card,
            placeholder_text="Введите email",
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.reg_email_entry.pack(padx=40, pady=(0, 20), fill="x")
        
        # Пароль
        password_label = ctk.CTkLabel(
            form_card,
            text="🔒 Пароль",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        password_label.pack(anchor="w", padx=40, pady=(0, 5))
        
        self.reg_password_entry = ctk.CTkEntry(
            form_card,
            placeholder_text="Введите пароль",
            height=40,
            font=ctk.CTkFont(size=14),
            show="•"
        )
        self.reg_password_entry.pack(padx=40, pady=(0, 20), fill="x")
        
        # Подтверждение пароля
        confirm_label = ctk.CTkLabel(
            form_card,
            text="✅ Подтверждение пароля",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        confirm_label.pack(anchor="w", padx=40, pady=(0, 5))
        
        self.reg_confirm_entry = ctk.CTkEntry(
            form_card,
            placeholder_text="Повторите пароль",
            height=40,
            font=ctk.CTkFont(size=14),
            show="•"
        )
        self.reg_confirm_entry.pack(padx=40, pady=(0, 20), fill="x")
        
        # Кнопки
        btn_frame = ctk.CTkFrame(form_card, fg_color="transparent")
        btn_frame.pack(pady=20, padx=40, fill="x")
        
        btn_register = ctk.CTkButton(
            btn_frame,
            text="Зарегистрироваться",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            corner_radius=8,
            fg_color="#9C27B0",
            hover_color="#7B1FA2",
            command=self.do_register
        )
        btn_register.pack(side="left", padx=(0, 10), expand=True, fill="x")
        
        btn_back = ctk.CTkButton(
            btn_frame,
            text="Назад",
            font=ctk.CTkFont(size=14),
            height=40,
            corner_radius=8,
            fg_color="transparent",
            border_width=2,
            border_color="#9C27B0",
            hover_color="#7B1FA2",
            command=self.show_auth_screen
        )
        btn_back.pack(side="right", padx=(10, 0), expand=True, fill="x")
    
    def do_register(self):
        name = self.reg_name_entry.get().strip()
        email = self.reg_email_entry.get().strip()
        password = self.reg_password_entry.get()
        confirm = self.reg_confirm_entry.get()
        
        if not name or not email or not password:
            messagebox.showerror("Ошибка", "Пожалуйста, заполните все поля!")
            return
        
        if password != confirm:
            messagebox.showerror("Ошибка", "Пароли не совпадают!")
            return
        
        employee = register_employee(name, email, password)
        if employee:
            messagebox.showinfo(
                "Успех", 
                f"✨ Регистрация успешна!\n\nВаш ID: {employee.employee_id}\nТеперь вы можете войти в систему."
            )
            self.show_login_form()
        else:
            messagebox.showerror("Ошибка", "Email уже существует в системе!")
    
    def show_employee_menu(self):
        self.clear_window()
        
        # Верхняя панель
        header_frame = ctk.CTkFrame(self.root, height=120, corner_radius=0)
        header_frame.pack(fill="x", padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        # Приветствие
        welcome_label = ctk.CTkLabel(
            header_frame,
            text=f"👋 Привет, {self.current_employee.name}!",
            font=ctk.CTkFont(size=22, weight="bold")
        )
        welcome_label.pack(pady=(15, 5))
        
        # ID сотрудника
        id_label = ctk.CTkLabel(
            header_frame,
            text=f"ID: {self.current_employee.employee_id} | Email: {self.current_employee.email}",
            font=ctk.CTkFont(size=11),
            text_color="gray70"
        )
        id_label.pack()
        
        # Статус панель
        status_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        status_frame.pack(pady=10)
        
        self.status_label = ctk.CTkLabel(
            status_frame,
            text="Статус: Загрузка...",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.status_label.pack(side="left", padx=10)
        
        self.duration_label = ctk.CTkLabel(
            status_frame,
            text="⏱ Время в сессии: --:--:--",
            font=ctk.CTkFont(size=12)
        )
        self.duration_label.pack(side="left", padx=10)
        
        # Разделитель
        separator = ctk.CTkFrame(self.root, height=2, fg_color="#9C27B0")
        separator.pack(fill="x", padx=20)
        
        # Основной контент
        content_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        content_frame.pack(fill="both", expand=True, padx=40, pady=20)
        
        content_frame.grid_rowconfigure(0, weight=1)
        content_frame.grid_rowconfigure(1, weight=1)
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_columnconfigure(1, weight=1)
        
        # Кнопки меню
        buttons_config = [
            ("✅ Отметить вход", self.do_check_in, "🌅 Начать рабочий день"),
            ("❌ Отметить выход", self.do_check_out, "🌙 Завершить рабочий день"),
            ("📊 Мой отчет", self.show_report, "📈 Статистика работы"),
            ("👥 Онлайн сотрудники", self.show_online, "👀 Кто сейчас работает")
        ]
        
        for i, (text, command, subtitle) in enumerate(buttons_config):
            row, col = i // 2, i % 2
            
            card = ctk.CTkFrame(content_frame, corner_radius=12, border_width=1, border_color="#9C27B0")
            card.grid(row=row, column=col, padx=12, pady=12, sticky="nsew")
            
            btn = ctk.CTkButton(
                card,
                text=text,
                font=ctk.CTkFont(size=16, weight="bold"),
                height=100,
                corner_radius=10,
                fg_color="#9C27B0",
                hover_color="#7B1FA2",
                command=command
            )
            btn.pack(expand=True, fill="both", padx=15, pady=15)
            
            subtitle_label = ctk.CTkLabel(
                card,
                text=subtitle,
                font=ctk.CTkFont(size=11),
                text_color="gray60"
            )
            subtitle_label.pack(pady=(0, 10))
        
        # Кнопка выхода
        logout_btn = ctk.CTkButton(
            content_frame,
            text="🚪 Выйти из аккаунта",
            font=ctk.CTkFont(size=13),
            height=40,
            corner_radius=8,
            fg_color="#9C27B0",
            hover_color="#7B1FA2",
            command=self.logout
        )
        logout_btn.grid(row=2, column=0, columnspan=2, padx=12, pady=12, sticky="ew")
        
        self.update_status()
    
    def update_status(self):
        if self.current_employee:
            status = get_current_status(self.current_employee.employee_id)
            session_duration = get_session_duration(self.current_employee.employee_id)
            duration_str = format_duration(session_duration) if session_duration else "00:00:00"
            
            if status == "В сети":
                self.status_label.configure(
                    text=f"✅ Статус: {status}",
                    text_color="#4CAF50"
                )
            else:
                self.status_label.configure(
                    text=f"⭕ Статус: {status}",
                    text_color="#9E9E9E"
                )
            
            self.duration_label.configure(text=f"⏱ Время в сессии: {duration_str}")
            self.status_update_id = self.root.after(1000, self.update_status)
    
    def do_check_in(self):
        if self.current_employee:
            entry = check_in(self.current_employee.employee_id)
            if entry:
                messagebox.showinfo(
                    "✅ Успех",
                    f"Вход отмечен!\n\nВремя: {format_datetime(entry.check_in)}\nХорошего рабочего дня!"
                )
            else:
                messagebox.showwarning(
                    "⚠️ Внимание",
                    "Вы уже отметили вход!"
                )
    
    def do_check_out(self):
        if self.current_employee:
            entry = check_out(self.current_employee.employee_id)
            if entry:
                duration = entry.duration()
                if duration:
                    hours = duration.total_seconds() / 3600
                    messagebox.showinfo(
                        "✅ Успех",
                        f"Выход отмечен!\n\n"
                        f"Время: {format_datetime(entry.check_out)}\n"
                        f"Вы отработали: {format_duration(duration)}\n"
                        f"({hours:.1f} часов)\n\nДо свидания!"
                    )
                else:
                    messagebox.showinfo("✅ Успех", f"Выход отмечен в {format_datetime(entry.check_out)}")
            else:
                messagebox.showwarning(
                    "⚠️ Внимание",
                    "Сначала нужно отметить вход!"
                )
    
    def show_report(self):
        if not self.current_employee:
            return
        
        report = generate_employee_report(self.current_employee.employee_id)
        if not report or not report['time_entries']:
            messagebox.showinfo("📊 Информация", "У вас пока нет записей о работе")
            return
        
        report_window = ctk.CTkToplevel(self.root)
        report_window.title(f"Отчет - {report['employee'].name}")
        report_window.geometry("850x600")
        
        report_window.update_idletasks()
        x = (report_window.winfo_screenwidth() // 2) - 425
        y = (report_window.winfo_screenheight() // 2) - 300
        report_window.geometry(f'+{x}+{y}')
        
        header = ctk.CTkFrame(report_window, height=100, corner_radius=0)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text=f"📊 Отчет сотрудника: {report['employee'].name}",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(pady=(15, 5))
        
        total_time = format_duration(report['total_time'])
        ctk.CTkLabel(
            header,
            text=f"⏱ Общее время работы: {total_time}",
            font=ctk.CTkFont(size=13)
        ).pack()
        
        ctk.CTkLabel(
            header,
            text=f"📅 Всего записей: {len(report['time_entries'])}",
            font=ctk.CTkFont(size=11),
            text_color="gray70"
        ).pack(pady=(5, 8))
        
        scrollable_frame = ctk.CTkScrollableFrame(report_window)
        scrollable_frame.pack(expand=True, fill="both", padx=20, pady=15)
        
        headers_frame = ctk.CTkFrame(scrollable_frame, fg_color="#9C27B0", height=35)
        headers_frame.pack(fill="x", pady=(0, 8))
        headers_frame.pack_propagate(False)
        
        ctk.CTkLabel(headers_frame, text="№", width=50, font=ctk.CTkFont(size=12, weight="bold")).pack(side="left", padx=5)
        ctk.CTkLabel(headers_frame, text="Вход", width=230, font=ctk.CTkFont(size=12, weight="bold")).pack(side="left", padx=5)
        ctk.CTkLabel(headers_frame, text="Выход", width=230, font=ctk.CTkFont(size=12, weight="bold")).pack(side="left", padx=5)
        ctk.CTkLabel(headers_frame, text="Длительность", width=150, font=ctk.CTkFont(size=12, weight="bold")).pack(side="left", padx=5)
        
        for i, entry in enumerate(report['time_entries'], 1):
            row_frame = ctk.CTkFrame(scrollable_frame, height=32)
            row_frame.pack(fill="x", pady=2)
            row_frame.pack_propagate(False)
            
            if i % 2 == 0:
                row_frame.configure(fg_color="gray25")
            
            ctk.CTkLabel(row_frame, text=str(i), width=50, font=ctk.CTkFont(size=11)).pack(side="left", padx=5)
            ctk.CTkLabel(row_frame, text=format_datetime(entry.check_in), width=230, font=ctk.CTkFont(size=11)).pack(side="left", padx=5)
            
            check_out_str = format_datetime(entry.check_out) if entry.check_out else "⏳ В работе"
            check_out_color = "#4CAF50" if entry.check_out else "#FF9800"
            out_label = ctk.CTkLabel(row_frame, text=check_out_str, width=230, text_color=check_out_color, font=ctk.CTkFont(size=11))
            out_label.pack(side="left", padx=5)
            
            duration_str = format_duration(entry.duration()) if entry.duration() else "В процессе"
            duration_color = "#4CAF50" if entry.duration() else "#FF9800"
            dur_label = ctk.CTkLabel(row_frame, text=duration_str, width=150, text_color=duration_color, font=ctk.CTkFont(size=11))
            dur_label.pack(side="left", padx=5)
    
    def show_online(self):
        online_employees = get_online_employees()
        
        if not online_employees:
            messagebox.showinfo("👥 Информация", "Сейчас нет сотрудников в сети")
            return
        
        online_window = ctk.CTkToplevel(self.root)
        online_window.title("Сотрудники в сети")
        online_window.geometry("500x400")
        
        online_window.update_idletasks()
        x = (online_window.winfo_screenwidth() // 2) - 250
        y = (online_window.winfo_screenheight() // 2) - 200
        online_window.geometry(f'+{x}+{y}')
        
        header = ctk.CTkFrame(online_window, height=70, corner_radius=0)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header,
            text=f"👥 Сотрудники в сети",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(pady=(12, 3))
        
        ctk.CTkLabel(
            header,
            text=f"Сейчас работает {len(online_employees)} человек",
            font=ctk.CTkFont(size=12),
            text_color="#4CAF50"
        ).pack()
        
        list_frame = ctk.CTkScrollableFrame(online_window)
        list_frame.pack(expand=True, fill="both", padx=20, pady=15)
        
        for emp in online_employees:
            item_frame = ctk.CTkFrame(list_frame, height=45, corner_radius=6)
            item_frame.pack(fill="x", pady=4)
            item_frame.pack_propagate(False)
            
            online_indicator = ctk.CTkLabel(
                item_frame,
                text="🟢",
                font=ctk.CTkFont(size=18)
            )
            online_indicator.pack(side="left", padx=12)
            
            info_label = ctk.CTkLabel(
                item_frame,
                text=f"{emp.name}",
                font=ctk.CTkFont(size=14, weight="bold"),
                anchor="w"
            )
            info_label.pack(side="left", padx=8, expand=True, fill="x")
            
            id_label = ctk.CTkLabel(
                item_frame,
                text=f"ID: {emp.employee_id}",
                font=ctk.CTkFont(size=11),
                text_color="gray70"
            )
            id_label.pack(side="right", padx=12)
    
    def logout(self):
        if self.status_update_id:
            self.root.after_cancel(self.status_update_id)
        self.current_employee = None
        self.show_auth_screen()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = ModernEmployeeTracker()
    app.run()