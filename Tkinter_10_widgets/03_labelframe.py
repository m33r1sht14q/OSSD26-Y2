import tkinter as tk

root = tk.Tk()
root.title("3. LabelFrame")
root.geometry("260x150")
root.resizable(False, False)

card = tk.LabelFrame(root, text="Student Info", padx=10, pady=10)
card.pack(fill="both", expand=True, padx=14, pady=14)

lbl = tk.Label(card, text="Name:")
lbl.pack(anchor="w")

name_entry = tk.Entry(card)
name_entry.insert(0, "Ali")
name_entry.pack(fill="x", pady=4)

root.mainloop()