import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from auth import authenticate, register_employee
from time_tracker import check_in, check_out, get_current_status, get_session_duration
from reports import generate_employee_report, get_online_employees
from utils import format_duration, format_datetime

class TimeTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Time Tracker (Tkinter)")
        self.root.geometry("400x450")
        self.current_employee = None
        self._show_login()

    def _show_login(self):
        self._clear()
        tk.Label(self.root, text="Вход / Регистрация", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Email:").pack()
        self.email_entry = tk.Entry(self.root, width=30)
        self.email_entry.pack(pady=5)

        tk.Label(self.root, text="Пароль:").pack()
        self.pass_entry = tk.Entry(self.root, show="*", width=30)
        self.pass_entry.pack(pady=5)

        tk.Button(self.root, text="Войти", command=self._login, width=15).pack(pady=5)
        tk.Button(self.root, text="Зарегистрироваться", command=self._register, width=15).pack()

    def _login(self):
        emp = authenticate(self.email_entry.get(), self.pass_entry.get())
        if emp:
            self.current_employee = emp
            self._show_main()
        else:
            messagebox.showerror("Ошибка", "Неверный email или пароль")

    def _register(self):
        name = self.email_entry.get().split("@")[0] or "User"
        emp = register_employee(name, self.email_entry.get(), self.pass_entry.get())
        if emp:
            messagebox.showinfo("Успех", f"Регистрация завершена. Ваш ID: {emp.employee_id}")
        else:
            messagebox.showwarning("Внимание", "Email уже занят")

    def _show_main(self):
        self._clear()
        tk.Label(self.root, text=f"Добро пожаловать, {self.current_employee.name}", font=("Arial", 14)).pack(pady=10)
        self.status_label = tk.Label(self.root, text="", font=("Arial", 12, "bold"))
        self.status_label.pack(pady=5)
        self._update_status()

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="✅ Отметить вход", command=self._check_in, width=18).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="🚪 Отметить выход", command=self._check_out, width=18).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="📊 Мой отчёт", command=self._show_report, width=18).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="👥 Онлайн", command=self._show_online, width=18).grid(row=1, column=1, padx=5, pady=5)
        tk.Button(self.root, text="Выйти", command=self._logout, bg="red", fg="white").pack(pady=10)

    def _update_status(self):
        status = get_current_status(self.current_employee.employee_id)
        dur = get_session_duration(self.current_employee.employee_id)
        self.status_label.config(text=f"Статус: {status} | Сессия: {format_duration(dur) if dur else 'Н/Д'}")

    def _check_in(self):
        entry = check_in(self.current_employee.employee_id)
        if entry:
            messagebox.showinfo("Успех", f"Вход отмечен в {format_datetime(entry.check_in)}")
        else:
            messagebox.showwarning("Внимание", "Вы уже в сети")
        self._update_status()

    def _check_out(self):
        entry = check_out(self.current_employee.employee_id)
        if entry:
            messagebox.showinfo("Успех", f"Выход отмечен в {format_datetime(entry.check_out)}")
        else:
            messagebox.showwarning("Внимание", "Не отмечен вход")
        self._update_status()

    def _show_report(self):
        report = generate_employee_report(self.current_employee.employee_id)
        if report:
            msg = f"Сотрудник: {report['employee'].name}\nОбщее время: {format_duration(report['total_time'])}\n\nЗаписи:\n"
            for e in report['time_entries']:
                msg += f"{format_datetime(e.check_in)} - {format_datetime(e.check_out) if e.check_out else 'Н/Д'} ({format_duration(e.duration())})\n"
            messagebox.showinfo("Отчёт", msg)

    def _show_online(self):
        online = get_online_employees()
        msg = "\n".join([f"{e.name} (ID: {e.employee_id})" for e in online]) if online else "Никого в сети"
        messagebox.showinfo("Онлайн сотрудники", msg)

    def _logout(self):
        self.current_employee = None
        self._show_login()

    def _clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = TimeTrackerApp(root)
    root.mainloop()