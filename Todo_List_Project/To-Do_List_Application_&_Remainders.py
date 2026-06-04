import tkinter as tk
from tkinter import messagebox, simpledialog
import json

# ---------------- APP ----------------
root = tk.Tk()
root.title("To-Do List Application")
root.state("zoomed")

# ---------------- DATA ----------------
file = "tasks.json"
lists = {}
current_list = None

# ---------------- LOAD / SAVE ----------------

def load_data():
    global lists
    try:
        with open(file, "r") as f:
            lists = json.load(f)
    except:
        lists = {}

def save_data():
    with open(file, "w") as f:
        json.dump(lists, f)

# ---------------- SIDEBAR ----------------

def open_sidebar():
    sidebar.place(x=0, y=0, width=280, height=root.winfo_height())

def close_sidebar():
    sidebar.place_forget()

def toggle_sidebar():
    if sidebar.winfo_ismapped():
        close_sidebar()
    else:
        open_sidebar()

# ---------------- LIST SYSTEM ----------------

def refresh_lists():
    list_box.delete(0, tk.END)
    for name in lists:
        list_box.insert(tk.END, name)

def select_list(event=None):
    global current_list
    sel = list_box.curselection()

    if sel:
        current_list = list_box.get(sel)
        load_tasks()
        update_list_actions()

def new_list():
    name = simpledialog.askstring("New List", "Enter list name:")
    if name:
        lists[name] = []
        refresh_lists()
        save_data()

def rename_list():
    global current_list
    if not current_list:
        return

    new = simpledialog.askstring("Rename List", "New name:")
    if new:
        lists[new] = lists.pop(current_list)
        current_list = new
        refresh_lists()
        load_tasks()
        save_data()

def delete_list():
    global current_list
    if not current_list:
        return

    if messagebox.askyesno("Delete List", f"Delete '{current_list}'?"):
        lists.pop(current_list)
        current_list = None
        refresh_lists()
        load_tasks()
        update_list_actions()
        save_data()

def update_list_actions():
    if current_list:
        rename_btn.config(state="normal")
        delete_btn.config(state="normal")
    else:
        rename_btn.config(state="disabled")
        delete_btn.config(state="disabled")

# ---------------- TASKS ----------------

def add_task(event=None):
    global current_list

    text = entry.get().strip()
    if not text:
        return

    if not current_list:
        current_list = "Default"
        if "Default" not in lists:
            lists["Default"] = []
        refresh_lists()

    lists[current_list].append({"text": text, "done": False})

    entry.delete(0, tk.END)
    load_tasks()
    save_data()

def delete_task():
    sel = task_list.curselection()

    if sel and current_list:
        lists[current_list].pop(sel[0])
        load_tasks()
        save_data()

def clear_tasks():
    if current_list and messagebox.askyesno("Clear", "Delete all tasks?"):
        lists[current_list] = []
        load_tasks()
        save_data()

def toggle_done(event=None):
    sel = task_list.curselection()

    if sel and current_list:
        i = sel[0]
        lists[current_list][i]["done"] = not lists[current_list][i]["done"]
        load_tasks()
        save_data()

def load_tasks():
    task_list.delete(0, tk.END)

    if not current_list:
        update_counter()
        return

    for t in lists[current_list]:
        mark = "✔" if t["done"] else "○"
        task_list.insert(tk.END, f"{mark} {t['text']}")

    update_counter()

def update_counter():
    counter_label.config(text=f"Tasks: {task_list.size()}")

# ---------------- THEME SYSTEM ----------------

def apply_theme(bg, entry_bg, fg, list_bg):
    root.configure(bg=bg)
    main.configure(bg=bg)
    top.configure(bg=bg)
    btn_frame.configure(bg=bg)

    sidebar.configure(bg="#1f1f1f")

    title.config(bg=bg, fg=fg)
    counter_label.config(bg=bg, fg=fg)

    entry.config(bg=entry_bg, fg=fg, insertbackground=fg)

    task_list.config(
        bg=list_bg,
        fg=fg,
        selectbackground="#1a73e8",
        selectforeground="white"
    )

def dark_theme():
    apply_theme("#202124", "#303134", "white", "#303134")

def light_theme():
    apply_theme("white", "white", "black", "white")

def system_theme():
    apply_theme("SystemButtonFace", "white", "black", "white")

# ---------------- SIDEBAR UI ----------------

def build_sidebar():
    global sidebar, list_box, rename_btn, delete_btn

    sidebar = tk.Frame(root, bg="#1f1f1f")

    # ❌ CLOSE BUTTON (NEW ADDITION)
    tk.Button(
        sidebar,
        text="❌ Close",
        command=close_sidebar
    ).pack(fill="x", padx=10, pady=5)

    tk.Label(sidebar, text="TASK LISTS",
             bg="#1f1f1f", fg="white",
             font=("Arial", 12, "bold")).pack(pady=10)

    tk.Button(sidebar, text="+ New List", command=new_list).pack(fill="x", padx=10, pady=2)

    list_box = tk.Listbox(sidebar, bg="#2a2a2a", fg="white")
    list_box.pack(fill="both", expand=True, padx=10)
    list_box.bind("<<ListboxSelect>>", select_list)

    rename_btn = tk.Button(sidebar, text="Rename List", command=rename_list)
    rename_btn.pack(fill="x", padx=10, pady=2)

    delete_btn = tk.Button(sidebar, text="Delete List", command=delete_list)
    delete_btn.pack(fill="x", padx=10, pady=2)

    tk.Label(sidebar, text="THEMES",
             bg="#1f1f1f", fg="gray").pack(anchor="w", padx=10, pady=10)

    tk.Button(sidebar, text="Dark Mode", command=dark_theme).pack(fill="x", padx=10, pady=2)
    tk.Button(sidebar, text="Light Mode", command=light_theme).pack(fill="x", padx=10, pady=2)
    tk.Button(sidebar, text="System Mode", command=system_theme).pack(fill="x", padx=10, pady=2)

    update_list_actions()

# ---------------- MAIN UI ----------------

main = tk.Frame(root, bg="#202124")
main.pack(fill="both", expand=True)

top = tk.Frame(main, bg="#202124")
top.pack(fill="x")

tk.Button(top, text="☰", command=toggle_sidebar,
          bg="#303134", fg="white", width=3).pack(side="left")

title = tk.Label(top, text="To-Do List Application",
                 bg="#202124", fg="white",
                 font=("Arial", 14, "bold"))
title.pack(side="left", padx=10)

counter_label = tk.Label(top, text="Tasks: 0",
                         bg="#202124", fg="white")
counter_label.pack(side="right", padx=10)

entry = tk.Entry(main, width=40)
entry.pack(pady=10)
entry.bind("<Return>", add_task)

btn_frame = tk.Frame(main, bg="#202124")
btn_frame.pack()

tk.Button(btn_frame, text="Add", command=add_task, width=10).pack(side="left", padx=5)
tk.Button(btn_frame, text="Delete", command=delete_task, width=10).pack(side="left", padx=5)
tk.Button(btn_frame, text="Clear", command=clear_tasks, width=10).pack(side="left", padx=5)

task_list = tk.Listbox(
    main,
    width=60,
    height=20,
    bg="#303134",
    fg="white",
    selectbackground="#1a73e8",
    selectforeground="white"
)
task_list.pack(pady=10)

task_list.bind("<Double-Button-1>", toggle_done)

# ---------------- INIT ----------------

load_data()
build_sidebar()
refresh_lists()

dark_theme()

root.mainloop()