import tkinter as tk

root = tk.Tk()
root.title("7. Spinbox")
root.geometry("260x160")
root.resizable(False, False)

lbl = tk.Label(root, text="Pick a number (1-10)")
lbl.pack(pady=8)

spin = tk.Spinbox(root, from_=1, to=10, width=6, state="readonly")
spin.pack(pady=4)

def find_square():
    n = int(spin.get())
    res.config(text=str(n) + " x " + str(n) + " = " + str(n * n))

btn = tk.Button(root, text="Find Square", command=find_square)
btn.pack(pady=8)

res = tk.Label(root, text="Result")
res.pack()

root.mainloop()