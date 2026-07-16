import tkinter as tk
from tkinter import ttk
import os
import sys
from tkinter import messagebox
from tkcalendar import DateEntry
from datetime import datetime
all_tasks = []
editing = False
dark_mode = False
window = tk.Tk()

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)
try:
   window.iconbitmap(resource_path("todo_icon.ico.ico"))
except:
    pass

window.title("📝TO-DO List Version 2")

window.geometry("900x700")
window.state("zoomed")
window.grid_columnconfigure(0, weight=0)
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=0)
window.grid_columnconfigure(3, weight=0)


window.configure(bg="#E8F6F3")
title = tk.Label(
    window,
    text="📝 TO-DO LIST APP",
    font=("SEGOE UI",26,"bold"),
    bg="#E8F6F3",
    fg="#2E4053"
)

title.grid(row=0,column=0,columnspan=4,pady=20)
task_label = tk.Label(
    window,
    text="Task",
    font=("Segoe UI",12,"bold"),
    bg="#E8F6F3"
)

task_label.grid(row=1,column=0,padx=15,pady=10,sticky="w")

task_entry = tk.Entry(
    window,
    width=40,
    font=("segoe UI",12)
)

task_entry.grid(row=1,column=1,padx=10,pady=10, sticky="ew")
priority_label = tk.Label(
    window,
    text="Priority",
    font=("Segoe UI",12,"bold"),
    bg="#E8F6F3"
)

priority_label.grid(row=2,column=0,padx=15,pady=10,sticky="w")
priority_combo = ttk.Combobox(
    window,
    values=["High","Medium","Low"],
    width=18,
    state="readonly"
)

priority_combo.grid(row=2,column=1,padx=10,pady=10, sticky="w")

priority_combo.current(0)
category_label = tk.Label(
    window,
    text="Category",
    font=("Segoe UI",12,"bold"),
    bg="#E8F6F3"
)

category_label.grid(row=2, column=2, padx=(0,5), pady=10, sticky="w")
category_combo = ttk.Combobox(
    window,
    values=[
        "📚Study",
        "💼Work",
        "👤Personal",
        "🛒Shopping",
        "❤️Health"
    ],
    width=18,
    font=("Segoe UI",11),
    state="readonly"
)

category_combo.grid(row=2, column=3, padx=(0,10), pady=10, sticky="w")

category_combo.current(0)
date_label = tk.Label(
    window,
    text="Date",
    font=("Segoe UI",12,"bold"),
    bg="#E8F6F3"
)

date_label.grid(row=3, column=0, padx=15, pady=10, sticky="w")
date_entry = DateEntry(
    window,
    width=18,
    font=("Segoe UI", 11),
    date_pattern="dd/mm/yyyy",
    bg="#27AE60",
    fg="white",
    borderwidth=2

)

date_entry.grid(row=3, column=1, padx=10, pady=10, sticky="w")
time_label = tk.Label(
    window,
    text="Time",
    font=("Segoe UI",12,"bold"),
    bg="#E8F6F3"
)

time_label.grid(row=3, column=2, padx=(0,5), pady=10, sticky="w")
hour_combo = ttk.Combobox(
    window,
    values=[f"{i:02}" for i in range(1,13)],
    width=4,
    state="readonly"
)
hour_combo.grid(row=3, column=3, padx=(0,0) ,sticky="w")
hour_combo.current(0)
mintue_combo=ttk.Combobox(
    window,
    values=[f"{i:02}" for i in range(60)],
    width=4,
    state="readonly"

)
mintue_combo.grid(row=3,column=3, sticky="w", padx=(50,10))
mintue_combo.current(0)
ampm_combo=ttk.Combobox(
    window,
    values=["AM", "PM"],
    width=4,
    state="readonly"
)
ampm_combo.grid(row=3, column=3, sticky="w", padx=(110,0))
ampm_combo.current(0)
def load_tasks():
    try:
        with open("tasks.txt", "r", encoding="utf-8") as file:
            for task in file:
                task=task.strip()
                all_tasks.append(task)
                task_list.insert(tk.END, task)
        update_counter()
    except FileNotFoundError:
        pass
search_label = tk.Label(
    window,
    text="🔍 Search:",
    font=("Segoe UI", 12, "bold"),
    bg=window["bg"]
)

search_label.grid(row=4, column=0, padx=15, pady=10, sticky="w")
search_entry = tk.Entry(
    window,
    width=40,
    font=("Segoe UI", 12)
)

search_entry.grid(row=4, column=1,  columnspan=2, padx=10, pady=15, sticky="ew")
counter_label = tk.Label(
    window,
    text="Total: 0 | Completed: 0 | Pending: 0",
    font=("segoe UI", 11, "bold"),
    bg=window["bg"],
    fg="blue"
)

counter_label.grid(row=5, column=0, columnspan=4, pady=10)
search_entry.bind("<KeyRelease>", lambda event: search_task())
def update_counter():
    total = len(all_tasks)

    completed = 0
    for task in all_tasks:
        if "✔️" in task:
            completed += 1

    pending = total - completed

    counter_label.config(
        text=f"Total: {total} | Completed: {completed} | Pending: {pending}"
    )

def edit_task():
    global editing
    editing = True
    selected = task_list.curselection()

    if not selected:
        messagebox.showwarning(
            "No Selection",
            "Please select a task to edit."
        )
        return

    index = selected[0]
    task = all_tasks[index]

    parts = task.split("|")

    # Task Name
    task_name = parts[0].replace("📌", "").replace("✔️", "").strip()

    # Priority
    priority = parts[1].replace("🔴", "").strip()

    # Category
    category = parts[2].replace("📂", "").strip()

    # Date
    date = parts[3].replace("📅", "").strip()

    # Time
    time = parts[4].replace("⏰", "").strip()

    # Fill widgets
    task_entry.delete(0, tk.END)
    task_entry.insert(0, task_name)

    priority_combo.set(priority)
    category_combo.set(category)

    date_entry.set_date(date)

    # Split time
    t, ampm = time.split()

    hour, minute = t.split(":")

    hour_combo.set(hour)
    mintue_combo.set(minute)
    ampm_combo.set(ampm)

    # Remove old task
    all_tasks.pop(index)
    task_list.delete(index)

    update_counter()

def add_task():
    task = task_entry.get()
    due_date = date_entry.get()
    if task.strip() == "":
        messagebox.showwarning(
            "Empty Task",
            "Please enter a task before clicking Add Task."
        )
        return
    priority = priority_combo.get()
    category = category_combo.get()
    date = date_entry.get()
    time=f"{hour_combo.get()}:{mintue_combo.get()} {ampm_combo.get()}"

    task_text = f"📌 {task} | 🔴 {priority} | 📂 {category} | 📅 {date} | ⏰ {time}"

    all_tasks.append(task_text)
    update_counter()

    task_list.insert(tk.END, task_text)

    with open("tasks.txt", "a",encoding="utf-8") as file:
        file.write(task_text+"\n")

    task_entry.delete(0, tk.END)

    priority_combo.current(0)

    category_combo.current(0)

    date_entry.set_date(datetime.today())
    time, ampm = time.split()

    hour_combo.current(0)
    mintue_combo.current(0)
    ampm_combo.current(0)

    global editing

    if editing:
        messagebox.showinfo(
            "Success",
            "✏️ Task updated successfully!"
        )
        editing = False
    else:
        messagebox.showinfo(
            "Success",
            "✅ Task added successfully!"
        )

add_button = tk.Button(
    window,
    text="➕ Add Task",
    font=("segoe UI", 11, "bold"),
    bg="#27AE60",
    fg="white",
    width=16,
    height=1,
    cursor="hand2",
    command=add_task
)

add_button.grid(row=4, column=3, padx=10, pady=15)
task_title = tk.Label(
    window,
    text="📋 TASK LIST",
    font=("Segoe UI", 14, "bold"),
    bg="#E8F6F3",
    fg="#2E4053"
)

task_title.grid(row=6, column=0, columnspan=4, pady=5)
task_list = tk.Listbox(
    window,
    width=90,
    height=10,
    font=("segoe UI", 11),
    bg="white",
    fg="black",
)

task_list.grid(row=7, column=0, columnspan=4, padx=15, pady=10)

scrollbar = tk.Scrollbar(window)
scrollbar.grid(row=7, column=4, sticky="ns")

task_list.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=task_list.yview)
def delete_task():
    selected = task_list.curselection()

    if not selected:
        messagebox.showwarning(
            "No Selection",
            "Please select a task to delete."
        )
        return
    confirm = messagebox.askyesno(
        "Delete Task",
        "Are you sure you want to delete this task?"
    )

    if not confirm:
        return
    index = selected[0]
    all_tasks.pop(index)
    task_list.delete(index)
    update_counter()
    with open("tasks.txt", "w", encoding="utf-8") as file:
        for i in range(task_list.size()):
            file.write(task_list.get(i) + "\n")
    messagebox.showinfo(
        "Success",
        "🗑 Task deleted successfully!"
    )
def complete_task():
    selected = task_list.curselection()

    if not selected:
        messagebox.showwarning(
            "No Selection",
            "Please select a task."
        )
        return

    index = selected[0]
    task = task_list.get(index)

    if task.startswith("✔️"):
        return

    completed_task = task.replace("📌", "✔️", 1)

    all_tasks[index] = completed_task

    task_list.delete(index)
    task_list.insert(index, completed_task)

    update_counter()
    with open("tasks.txt", "w", encoding="utf-8") as file:
        for i in range(task_list.size()):
            file.write(task_list.get(i) + "\n")
    messagebox.showinfo(
        "Success",
        "✔️ Task marked as completed!"
    )
complete_button = tk.Button(
    window,
    text="✔ Complete",
    font=("segoe UI", 11, "bold"),
    bg="#2980B9",
    fg="white",
    width=16,
    height=1,
    cursor="hand2",
    command=complete_task
)

complete_button.grid(row=9, column=0, padx=10, pady=10)
delete_button = tk.Button(
    window,
    text="🗑 Delete Task",
    font=("Segoe UI", 11, "bold"),
    bg="#C0392B",
    fg="white",
    width=16,
    height=1,
    command=delete_task
)

delete_button.grid(row=9, column=1, padx=10, pady=10)
def search_task():
    search = search_entry.get().lower()

    task_list.delete(0, tk.END)

    if search =="":
        for task in all_tasks:
            task_list.insert(tk.END, task)

    else:
      for task in all_tasks:
        if search in task.lower():
            task_list.insert(tk.END, task)
edit_button = tk.Button(
    window,
    text="✏️ Edit Task",
    font=("segoe UI", 11, "bold"),
    bg="#F39C12",
    fg="white",
    width=16,
    height=1,
    command=edit_task
)

edit_button.grid(row=9, column=2, padx=10, pady=10)
def sort_tasks():
    priority_order = {
        "High": 0,
        "Medium": 1,
        "Low": 2
    }

    all_tasks.sort(
        key=lambda task: priority_order[
            task.split("|")[1].replace("🔴", "").strip()
        ]
    )

    task_list.delete(0, tk.END)

    for task in all_tasks:
        task_list.insert(tk.END, task)

    with open("tasks.txt", "w", encoding="utf-8") as file:
        for task in all_tasks:
            file.write(task + "\n")
from datetime import datetime

def sort_by_date():
    all_tasks.sort(
        key=lambda task: datetime.strptime(
            task.split("|")[3].replace("📅", "").strip(),
            "%d/%m/%Y"
        )
    )

    task_list.delete(0, tk.END)

    for task in all_tasks:
        task_list.insert(tk.END, task)

    with open("tasks.txt", "w", encoding="utf-8") as file:
        for task in all_tasks:
            file.write(task + "\n")
sort_button = tk.Button(
    window,
    text="📊 Sort Priority",
    font=("segoe UI", 11, "bold"),
    bg="#8E44AD",
    fg="white",
    width=16,
    height=1,
    command=sort_tasks
)

sort_button.grid(row=11, column=0, padx=10, pady=10)

date_sort_button = tk.Button(
    window,
    text="📅 Sort Date",
    font=("segoe UI", 11, "bold"),
    bg="#16A085",
    fg="white",
    width=16,
    height=1,
    command=sort_by_date
)

date_sort_button.grid(row=11, column=1, padx=10, pady=10)

def toggle_theme():
    global dark_mode

    dark_mode = not dark_mode

    if dark_mode:
        bg = "#2C3E50"
        fg = "white"
        entry_bg = "#34495E"
        button_bg = "#1F2D3A"
    else:
        bg = "#E8F6F3"
        fg = "black"
        entry_bg = "white"
        button_bg = None

    window.configure(bg=bg)

    labels = [
        title,
        task_label,
        priority_label,
        category_label,
        date_label,
        time_label,
        search_label,
        counter_label
    ]

    for label in labels:
        label.configure(bg=bg, fg=fg)

    task_entry.configure(bg=entry_bg, fg=fg)
    search_entry.configure(bg=entry_bg, fg=fg)
    task_list.configure(bg=entry_bg, fg=fg)

    buttons = [
        add_button,
        complete_button,
        delete_button,
        edit_button,
        sort_button,
        date_sort_button,
        theme_button
    ]

    if dark_mode:
        for button in buttons:
            button.configure(bg=button_bg, fg="white")
    else:
        add_button.configure(bg="#27AE60", fg="white")
        complete_button.configure(bg="#3498DB", fg="white")
        delete_button.configure(bg="#E74C3C", fg="white")
        edit_button.configure(bg="#3498DB", fg="white")
        sort_button.configure(bg="#9B59B6", fg="white")
        date_sort_button.configure(bg="#16A085", fg="white")
        theme_button.configure(bg="#2C3E50", fg="white")
theme_button = tk.Button(
    window,
    text="🌙 Dark Mode",
    font=("segoe UI", 11, "bold"),
    bg="#2C3E50",
    fg="white",
    width=16,
    height=1,
    command=toggle_theme
)

theme_button.grid(row=11, column=2, padx=10, pady=10)

def check_reminders():
    today = datetime.today().strftime("%d/%m/%Y")

    reminder_tasks = []

    for task in all_tasks:
        try:
            date = task.split("|")[3].replace("📅", "").strip()

            if date == today:
                reminder_tasks.append(task)
        except:
            pass

    if reminder_tasks:
        message = "You have the following task(s) due today:\n\n"

        for task in reminder_tasks:
            message += "• " + task + "\n"

        messagebox.showinfo("Reminder", message)
load_tasks()
check_reminders()

from datetime import datetime
def check_reminders():
    today = datetime.now().strftime("%d/%m/%Y")

    reminders = []

    for i in range(task_list.size()):
        task = task_list.get(i)

        if f"📅 {today}" in task:
            reminders.append(task)
    if reminders:
            messagebox.showinfo(
                "🔔 Today's Reminders",
                "\n\n".join(reminders)
            )

check_reminders()
window.mainloop()