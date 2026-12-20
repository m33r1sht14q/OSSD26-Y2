import tkinter as tk

root = tk.Tk()
root.title("5. Radiobutton")
root.geometry("260x180")
root.resizable(False, False)

color_var = tk.StringVar(value="white")

def change_bg():
    c = color_var.get()
    root.config(bg=c)
    lbl.config(text="Color: " + c, bg=c)

rb1 = tk.Radiobutton(root, text="Light Blue", variable=color_var, value="lightblue", command=change_bg)
rb1.pack(anchor="w", padx=30, pady=3)

rb2 = tk.Radiobutton(root, text="Light Green", variable=color_var, value="lightgreen", command=change_bg)
rb2.pack(anchor="w", padx=30, pady=3)

rb3 = tk.Radiobutton(root, text="Light Yellow", variable=color_var, value="lightyellow", command=change_bg)
rb3.pack(anchor="w", padx=30, pady=3)

lbl = tk.Label(root, text="Color: white", bg="white")
lbl.pack(pady=12)

root.mainloop()