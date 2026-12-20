import tkinter as tk

root = tk.Tk()
root.title("2. Menu")
root.geometry("260x150")
root.resizable(False, False)

lbl = tk.Label(root, text="Click File menu above")
lbl.pack(pady=45)

def say_hello():
    lbl.config(text="Hello from Menu!")

menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Say Hello", command=say_hello)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.destroy)

menu_bar.add_cascade(label="File", menu=file_menu)
root.config(menu=menu_bar)

root.mainloop()