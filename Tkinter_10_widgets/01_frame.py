import tkinter as tk

root = tk.Tk()
root.title("1. Frame")
root.geometry("260x170")
root.resizable(False, False)

top_frame = tk.Frame(root, bg="lightblue", bd=2, relief="solid", padx=10, pady=10)
top_frame.pack(fill="x", padx=12, pady=12)

lbl = tk.Label(top_frame, text="Inside Top Frame", bg="lightblue", font=("Arial", 11))
lbl.pack()

btn_frame = tk.Frame(root, bg="lightgray", bd=2, relief="solid", padx=10, pady=10)
btn_frame.pack(fill="x", padx=12)

left_btn = tk.Button(btn_frame, text="Left", width=8, command=lambda: lbl.config(text="Left Clicked"))
left_btn.pack(side=tk.LEFT, padx=8)

right_btn = tk.Button(btn_frame, text="Right", width=8, command=lambda: lbl.config(text="Right Clicked"))
right_btn.pack(side=tk.RIGHT, padx=8)

root.mainloop()