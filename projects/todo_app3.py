import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import threading
import time

root = tk.Tk()
root.title("Smart To-Do App")
root.geometry("500x600")

task_entry = tk.Entry(root, width=30)
task_entry.pack(pady=5)
deadline_entry = tk.Entry(root, width=20)
deadline_entry.pack(pady=5)
deadline_entry.insert(0, "YYYY-MM-DD HH:MM")

task_listbox = tk.Listbox(root, width=50, height=15)
task_listbox.pack(pady=10)

def add_task():
    task = task_entry.get()
    deadline = deadline_entry.get()
    if task != "":
        try:
            datetime.strptime(deadline, "%Y-%m-%d %H:%M")
            task_listbox.insert(tk.END, f"{task}  ⏰ {deadline}")
            task_entry.delete(0, tk.END)
            deadline_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Invalid Date", "Use format YYYY-MM-DD HH:MM")

def check_reminders():
    while True:
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        for i in range(task_listbox.size()):
            item = task_listbox.get(i)
            if "⏰" in item:
                task, deadline = item.split("  ⏰ ")
                task_time_obj = datetime.strptime(deadline, "%Y-%m-%d %H:%M")
                now_obj = datetime.now()
                if now_obj > task_time_obj:
                    task_listbox.itemconfig(i, fg="red")
                if now == deadline:
                    task_listbox.itemconfig(i, fg="orange")
                    messagebox.showinfo("Reminder", f"{task}")
        time.sleep(30)

add_button = tk.Button(root, text="Add Task", command=add_task)
add_button.pack(pady=5)

threading.Thread(target=check_reminders, daemon=True).start()
root.mainloop()
