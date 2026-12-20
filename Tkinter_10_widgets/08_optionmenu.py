import tkinter as tk

root = tk.Tk()
root.title("8. OptionMenu")
root.geometry("260x150")
root.resizable(False, False)

choice = tk.StringVar(value="Python")

def show_choice(val):
    res.config(text="Selected: " + val)

menu = tk.OptionMenu(root, choice, "Python", "C++", "SQL", "Linux", command=show_choice)
menu.pack(pady=18)

res = tk.Label(root, text="Selected: Python")
res.pack()

root.mainloop()