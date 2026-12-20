import tkinter as tk

root = tk.Tk()
root.title("9. Listbox")
root.geometry("260x210")
root.resizable(False, False)

lb = tk.Listbox(root, height=5)
for item in ["Apple", "Mango", "Banana", "Orange", "Grapes"]:
    lb.insert(tk.END, item)
lb.pack(pady=10)

def show_item():
    sel = lb.curselection()
    if sel:
        res.config(text="Picked: " + lb.get(sel[0]))

btn = tk.Button(root, text="Show Picked", command=show_item)
btn.pack(pady=4)

res = tk.Label(root, text="Picked: None")
res.pack(pady=4)

root.mainloop()