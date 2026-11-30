import tkinter as tk
root = tk.Tk()
root.title("This is my first GUI application")
root.geometry("500x600")


from tkinter import ttk
progress=ttk.Progressbar(
    root,
    orient="horizontal",
    length=200,
    mode="determinate",
    maximum=100
)
progress.pack()
root.mainloop()