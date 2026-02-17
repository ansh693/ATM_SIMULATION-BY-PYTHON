import tkinter as tk
from tkinter import messagebox
import json
from datetime import datetime
import threading
import time

# Try to import playsound; if unavailable provide a fallback using winsound (Windows) or tk bell
try:
    from playsound import playsound # pyright: ignore[reportMissingImports]
    _have_playsound = True
except Exception:
    _have_playsound = False
    import platform
    if platform.system() == "Windows":
        try:
            import winsound
        except Exception:
            winsound = None
    else:
        winsound = None

# --- Main Window ---
root = tk.Tk()
root.title("Smart To-Do App")
root.geometry("500x600")

# --- Title ---
title_label = tk.Label(root, text="📝 My To-Do List", font=("Comic Sans MS", 18, "bold"))
title_label.pack(pady=10)

# --- Entry Boxes ---
task_entry = tk.Entry(root, font=("Arial", 14), width=30)
task_entry.pack(pady=5)

deadline_entry = tk.Entry(root, font=("Arial", 14), width=30)
deadline_entry.pack(pady=5)
deadline_entry.insert(0, "Deadline (YYYY-MM-DD HH:MM)")

# --- Listbox ---
task_listbox = tk.Listbox(root, width=55, height=15, font=("Arial", 12))
task_listbox.pack(pady=10)

# --- Load tasks from file ---
def load_tasks():
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
            for task, deadline in tasks:
                task_listbox.insert(tk.END, f"{task}  ⏰ {deadline}")
    except FileNotFoundError:
        pass

# --- Save tasks to file ---
def save_tasks():
    tasks = []
    for item in task_listbox.get(0, tk.END):
        if "⏰" in item:
            task, deadline = item.split("  ⏰ ")
            tasks.append([task, deadline])
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)

# --- Functions ---
def add_task():
    task = task_entry.get()
    deadline = deadline_entry.get()
    if task != "":
        try:
            datetime.strptime(deadline, "%Y-%m-%d %H:%M")  # validate format
            task_listbox.insert(tk.END, f"{task}  ⏰ {deadline}")
            task_entry.delete(0, tk.END)
            deadline_entry.delete(0, tk.END)
            save_tasks()
        except ValueError:
            messagebox.showerror("Invalid Date", "Enter deadline in format YYYY-MM-DD HH:MM")

def delete_task():
    try:
        selected_index = task_listbox.curselection()[0]
        task_listbox.delete(selected_index)
        save_tasks()
    except IndexError:
        pass

def clear_all():
    task_listbox.delete(0, tk.END)
    save_tasks()

# --- Alarm/Reminder Function ---
def play_alarm(sound_file="alarm.mp3"):
    # Prefer playsound if available
    if _have_playsound:
        try:
            playsound(sound_file)
            return
        except Exception:
            pass
    # Fallback to winsound on Windows
    try:
        if 'winsound' in globals() and winsound:
            winsound.PlaySound(sound_file, winsound.SND_FILENAME | winsound.SND_ASYNC)
        else:
            # As a last resort, use the Tk bell
            try:
                root.bell()
            except Exception:
                pass
    except Exception:
        try:
            root.bell()
        except Exception:
            pass

def check_reminders():
    while True:
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
        now_obj = datetime.now()
        for i in range(task_listbox.size()):
            item = task_listbox.get(i)
            if "⏰" in item:
                task, deadline = item.split("  ⏰ ")
                try:
                    task_time_obj = datetime.strptime(deadline, "%Y-%m-%d %H:%M")
                except ValueError:
                    # Skip items with invalid deadline format
                    continue

                # Highlight overdue tasks in red
                if now_obj > task_time_obj:
                    task_listbox.itemconfig(i, fg="red")

                # Trigger alarm at exact time
                if now_str == deadline:
                    task_listbox.itemconfig(i, fg="orange")  # highlight current alert
                    messagebox.showinfo("Task Reminder", f"Reminder: {task}")
                    play_alarm("alarm.mp3")
        time.sleep(30)

def edit_task():
    try:
        selected_index = task_listbox.curselection()[0]
        item = task_listbox.get(selected_index)
        if "⏰" in item:
            task, deadline = item.split("  ⏰ ")
        else:
            task, deadline = item, ""
        # populate the entry fields for editing
        task_entry.delete(0, tk.END)
        task_entry.insert(0, task)
        deadline_entry.delete(0, tk.END)
        deadline_entry.insert(0, deadline)
        # remove the original item so user can re-add after editing
        task_listbox.delete(selected_index)
        save_tasks()
    except IndexError:
        pass

# --- Buttons ---
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_button = tk.Button(button_frame, text="Add Task", font=("Arial", 12), bg="#4CAF50", fg="white", command=add_task)
add_button.grid(row=0, column=0, padx=5)

edit_button = tk.Button(button_frame, text="Edit Task", font=("Arial", 12), bg="#FF9800", fg="white", command=edit_task)
edit_button.grid(row=0, column=1, padx=5)

delete_button = tk.Button(button_frame, text="Delete Task", font=("Arial", 12), bg="#f44336", fg="white", command=delete_task)
delete_button.grid(row=0, column=2, padx=5)

clear_button = tk.Button(button_frame, text="Clear All", font=("Arial", 12), bg="#9C27B0", fg="white", command=clear_all)
clear_button.grid(row=0, column=3, padx=5)

# --- Load existing tasks ---
load_tasks()

# --- Start reminder thread ---
reminder_thread = threading.Thread(target=check_reminders, daemon=True)
reminder_thread.start()

# --- Run App ---
root.mainloop()
