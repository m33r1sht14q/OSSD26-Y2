import tkinter as tk

root = tk.Tk()
root.title("4. Checkbutton")
root.geometry("260x140")
root.resizable(False, False)

pwd = tk.Entry(root, show="*", font=("Arial", 12))
pwd.insert(0, "abc123")
pwd.pack(pady=15)

show_var = tk.BooleanVar(value=False)

def toggle():
    if show_var.get():
        pwd.config(show="")
    else:
        pwd.config(show="*")

chk = tk.Checkbutton(root, text="Show Password", variable=show_var, command=toggle)
chk.pack()

root.mainloop()