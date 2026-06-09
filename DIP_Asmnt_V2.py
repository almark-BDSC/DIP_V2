import tkinter as tk
from tkinter import messagebox
import json

# Load tasks from file
def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except:
        return []

# Save tasks to file
def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

# Refresh task list
def update_listbox():
    task_list.delete(0, tk.END)

    for task in tasks:
        status = "✓ Done" if task["done"] else "✗ Not Done"
        task_list.insert(
            tk.END,
            f"{task['task']} - {status}"
        )

# Add task
def add_task():
    task_name = task_entry.get().strip()

    if task_name == "":
        messagebox.showerror(
            "Error",
            "Please enter a task."
        )
        return

    tasks.append({
        "task": task_name,
        "done": False
    })

    update_listbox()
    task_entry.delete(0, tk.END)