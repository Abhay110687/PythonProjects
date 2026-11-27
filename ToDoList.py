# -*- coding: utf-8 -*-
"""
Created on Sat Aug 23 15:42:45 2025

@author: abhay

This program is created for learning purpose, so some error are expected

"""

import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("To-Do List")
root.geometry("600x600")
root.resizable(True, True)

tasks = []

# Add task
def add_task():
    task = entry.get()
    if task:
        tasks.append(task)
        update_listbox()
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Input Error", "Please enter a task.")

# Delete selected task
def delete_task():
    selected = listbox.curselection()
    if selected:
        tasks.pop(selected[0])
        update_listbox()
    else:
        messagebox.showwarning("Selection Error", "Please select a task to delete.")

# Mark task as done
def mark_done():
    selected = listbox.curselection()
    if selected:
        task = tasks[selected[0]]
        tasks[selected[0]] = f"✔️ {task}"
        update_listbox()
    else:
        messagebox.showwarning("Selection Error", "Please select a task to mark as done.")

# Update listbox
def update_listbox():
    listbox.delete(0, tk.END)
    for task in tasks:
        listbox.insert(tk.END, task)
        
# Save in File
def save_File():
    print("Inside Save_File")
    with open("MyToDo.txt","w") as file:
        for task in tasks:
            print(task + "\n")
            file.write(task + "\n")
            
# to load from File
def load_File():
    tasks.clear()
    with open("MyToDo.txt","r") as file:
        for line in file:
            tasks.append(line.strip())
    update_listbox()

# UI Elements
entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=10)

add_btn = tk.Button(root, text="Add Task", command=add_task)
add_btn.pack(pady=5)

listbox = tk.Listbox(root, width=40, height=15, font=("Arial", 12))
listbox.pack(pady=10)

done_btn = tk.Button(root, text="Mark as Done", command=mark_done)
done_btn.pack(pady=5,padx=5)

delete_btn = tk.Button(root, text="Delete Task", command=delete_task)
delete_btn.pack(pady=5,padx=5)

save_btn = tk.Button(root, text="Save to file", command=save_File)
save_btn.pack(pady=5,padx=5)

load_btn = tk.Button(root, text="Load from file", command=load_File)
load_btn.pack(pady=5,padx=5)

# Run the app
root.mainloop()

