import tkinter as tk
root = tk.Tk()
root.title("This is my first GUI application")
root.geometry("500x600")

py=tk.IntVar()
check=tk.Checkbutton(root,text="python",variable=py)
check.pack()
def show():
    print(py.get())
tk.Button(root,text="Submit",command=show).pack()
root.mainloop()    