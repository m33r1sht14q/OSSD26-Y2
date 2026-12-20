import tkinter as tk

root = tk.Tk()
root.title("6. Scale")
root.geometry("280x160")
root.resizable(False, False)

lbl = tk.Label(root, text="Hello Tkinter", font=("Arial", 14))
lbl.pack(pady=18)

def resize(val):
    lbl.config(font=("Arial", int(val)))

slider = tk.Scale(root, from_=10, to=28, orient=tk.HORIZONTAL, label="Font Size", command=resize)
slider.set(14)
slider.pack(fill="x", padx=20)

root.mainloop()