import tkinter as tk
from tkinter import messagebox
from datetime import datetime

tasks = []

def add_task():
    name = task_entry.get()
    priority = priority_entry.get().lower()
    deadline = deadline_entry.get()

    if name == "":
        messagebox.showerror("Error", "Task cannot be empty")
        return

    if priority not in ["high", "low"]:
        priority = "low"

    tasks.append({
        "name": name,
        "priority": priority,
        "done": False,
        "deadline": deadline
    })

    update_list()
    task_entry.delete(0, tk.END)
    priority_entry.delete(0, tk.END)
    deadline_entry.delete(0, tk.END)


def update_list():
    listbox.delete(0, tk.END)
    today = datetime.today()

    for i, task in enumerate(tasks):
        status = "✔" if task["done"] else "❌"

        try:
            due_date = datetime.strptime(task["deadline"], "%Y-%m-%d")
            if not task["done"]:
                if due_date < today:
                    status += " ⚠ Overdue"
                elif (due_date - today).days <= 1:
                    status += " ⏳ Soon"
        except:
            pass

        text = f"{task['name']} | {task['priority']} | {status} | {task['deadline']}"
        listbox.insert(tk.END, text)


def mark_done():
    selected = listbox.curselection()
    if selected:
        tasks[selected[0]]["done"] = True
        update_list()


def delete_task():
    selected = listbox.curselection()
    if selected:
        tasks.pop(selected[0])
        update_list()


# GUI
root = tk.Tk()
root.title("Smart To-Do List")
root.geometry("500x400")

tk.Label(root, text="Task").pack()
task_entry = tk.Entry(root)
task_entry.pack()

tk.Label(root, text="Priority (high/low)").pack()
priority_entry = tk.Entry(root)
priority_entry.pack()

tk.Label(root, text="Deadline (YYYY-MM-DD)").pack()
deadline_entry = tk.Entry(root)
deadline_entry.pack()

tk.Button(root, text="Add Task", command=add_task).pack(pady=5)
tk.Button(root, text="Mark Done", command=mark_done).pack(pady=5)
tk.Button(root, text="Delete Task", command=delete_task).pack(pady=5)

listbox = tk.Listbox(root, width=60)
listbox.pack(pady=10)

root.mainloop()