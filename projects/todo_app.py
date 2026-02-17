'''import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Smart To-Do App")
root.geometry("400x500")   # width x height

# Add a title label
title_label = tk.Label(root, text="📝 My To-Do List", font=("tahoma", 18, "bold"))
title_label.pack(pady=10)


# --- Entry box for typing tasks ---
task_entry = tk.Entry(root, font=("tahoma", 14), width=25)
task_entry.pack(pady=10)

# --- Listbox to show tasks ---
task_listbox = tk.Listbox(root, width=40, height=15, font=("tahoma", 12))
task_listbox.pack(pady=10)

# --- Function to add task ---
def add_task():
    task = task_entry.get()
    if task != "":
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)  # clear input box



# --- Function to delete selected task ---
def delete_task():
    try:
        selected_index = task_listbox.curselection()[0]
        task_listbox.delete(selected_index)
    except IndexError:
        pass  # if nothing selected, do nothing

# --- Function to clear all tasks ---
def clear_all():
    task_listbox.delete(0, tk.END)

# --- Buttons ---
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_button = tk.Button(button_frame, text="Add Task", font=("Arial", 12), bg="#4CAF50", fg="white", command=add_task)
add_button.grid(row=0, column=0, padx=5)

delete_button = tk.Button(button_frame, text="Delete Task", font=("Arial", 12), bg="#f44336", fg="white", command=delete_task)
delete_button.grid(row=0, column=1, padx=5)

clear_button = tk.Button(button_frame, text="Clear All", font=("Arial", 12), bg="#9C27B0", fg="white", command=clear_all)
clear_button.grid(row=0, column=2, padx=5)



# Run the app
root.mainloop()'''
