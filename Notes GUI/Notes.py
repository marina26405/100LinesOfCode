import os
import tkinter as tk
import tkinter.scrolledtext as tkscroll
from tkinter import messagebox, ttk
from tkinter.filedialog import asksaveasfilename

root = tk.Tk()
root.geometry("1000x600")
root.title("Notes")
action = None


def back(frame):
    if frame == "show":
        show_frame.lower()
    elif frame == "display":
        display_frame.lower()
        dis_label.delete(1.0, tk.END)

    title_var.set("")
    body.delete(1.0, tk.END)


def save():
    title_text = title_var.get().strip()
    content = body.get(1.0, tk.END)

    save_file = asksaveasfilename(
        initialfile=f"{title_text}.txt" if title_text else "note.txt",
        defaultextension=".txt",
        filetypes=[("All Files", "*.*"), ("Text Documents", "*.txt")],
    )

    if not save_file:
        return

    try:
        with open(save_file, "w", encoding="utf-8") as file:
            file.write(content)
    except OSError as error:
        messagebox.showerror("Save error", f"Could not save file:\n{error}")


def show():
    global action
    action = "show"
    view()


def remove():
    global action
    action = "remove"
    view()


def view():
    tree.delete(*tree.get_children())

    for file_name in os.listdir():
        if file_name.endswith(".txt") and os.path.isfile(file_name):
            note_title = file_name[:-4]
            tree.insert("", tk.END, values=(note_title,))

    show_frame.lift()


def on_double_click(event):
    selected_item = tree.identify_row(event.y)
    if not selected_item:
        return

    title = tree.item(selected_item, "values")[0]
    file_name = f"{title}.txt"

    if action == "show":
        if os.path.exists(file_name):
            display(file_name)
        else:
            messagebox.showerror("Open error", "Selected file does not exist.")

    elif action == "remove":
        if os.path.exists(file_name):
            try:
                os.remove(file_name)
                view()
            except OSError as error:
                messagebox.showerror("Delete error",
                                     f"Could not delete file:\n{error}")
        else:
            messagebox.showerror("Delete error",
                                 "Selected file does not exist.")


def display(file_name):
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            content = file.read()

        dis_label.delete(1.0, tk.END)
        dis_label.insert(1.0, content)
        display_frame.lift()
    except OSError as error:
        messagebox.showerror("Open error",
                             f"Could not open file:\n{error}")


main_frame = tk.Frame(root, bg="#C2C0BE")
main_frame.place(relx=0, rely=0, relwidth=1, relheight=1)
main_frame.lift()

show_frame = tk.Frame(root, bg="#C2C0BE")
show_frame.place(relx=0, rely=0, relwidth=1, relheight=1)
show_frame.lower()

display_frame = tk.Frame(root, bg="#C2C0BE")
display_frame.place(relx=0, rely=0, relwidth=1, relheight=1)
display_frame.lower()

title_label = tk.Label(
    main_frame, text="Title  :  ", font=("Calibiri", 20), bg="#BEB4AA", relief=tk.RAISED
)
title_label.place(relx=0.1, rely=0.05, relwidth=0.1, relheight=0.08)

title_var = tk.StringVar()
title = tk.Entry(
    main_frame, textvariable=title_var, font=("Calibiri", 20), relief=tk.RAISED
)
title.place(relx=0.2, rely=0.05, relwidth=0.6, relheight=0.08)

body = tk.Text(main_frame, font=("Calibiri", 16), relief=tk.RAISED)
body.place(relx=0.2, rely=0.2, relwidth=0.6, relheight=0.5)

save_btn = tk.Button(main_frame, text="Save", font=("Calibiri", 20), command=save)
save_btn.place(relx=0.4, rely=0.8, relwidth=0.2, relheight=0.1)

show_btn = tk.Button(main_frame, text="Show All", font=("Calibiri", 20), command=show)
show_btn.place(relx=0.7, rely=0.8, relwidth=0.2, relheight=0.1)

style = ttk.Style()
style.theme_use("clam")
style.configure("mystyle.Treeview", font=("Calibri", 14), rowheight=50)
style.configure("mystyle.Treeview.Heading", font=("Calibri", 18, "bold"))

tree = ttk.Treeview(
    show_frame, selectmode="browse", style="mystyle.Treeview", show=["headings"]
)
tree["columns"] = ("0",)
tree.heading("0", text="Title")
tree.column("0", minwidth=100, width=275)
tree.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.7)
tree.bind("<Double-1>", on_double_click)

remove_btn = tk.Button(main_frame, text="Delete", font=("Calibiri", 20), command=remove)
remove_btn.place(relx=0.1, rely=0.8, relwidth=0.2, relheight=0.1)

dis_label = tkscroll.ScrolledText(
    display_frame, font=("Calibiri", 20), bg="#ffffff", relief=tk.GROOVE
)
dis_label.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.7)

back_btn_show = tk.Button(
    show_frame, text="Back", font=("Calibiri", 20), command=lambda: back("show")
)
back_btn_show.place(relx=0.4, rely=0.85, relwidth=0.2, relheight=0.1)

back_btn_display = tk.Button(
    display_frame, text="Back", font=("Calibiri", 20), command=lambda: back("display")
)
back_btn_display.place(relx=0.4, rely=0.85, relwidth=0.2, relheight=0.1)

root.mainloop()
