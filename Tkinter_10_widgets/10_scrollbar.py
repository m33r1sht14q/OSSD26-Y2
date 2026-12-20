import tkinter as tk

root = tk.Tk()
root.title("10. Scrollbar")
root.geometry("260x190")
root.resizable(False, False)

lbl = tk.Label(root, text="Scroll the list")
lbl.pack(pady=6)

box = tk.Frame(root)
box.pack(fill="both", expand=True, padx=20, pady=8)

scroll = tk.Scrollbar(box)
scroll.pack(side=tk.RIGHT, fill=tk.Y)

lb = tk.Listbox(box, height=6, yscrollcommand=scroll.set)
for i in range(1, 21):
    lb.insert(tk.END, "Item " + str(i))
lb.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scroll.config(command=lb.yview)

root.mainloop()