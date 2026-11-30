import tkinter as tk
root = tk.Tk()
root.title("This is my first GUI application")
root.geometry("500x600")

tk.Label(root, text="Enter something").grid(row=0,column=1)
entry=tk.Entry(root)
entry.grid(row=0,column=2)
l1=tk.Label(root,bg="yellow", fg="blue")
l1.grid(row=0,column=1)
def showdata():
    data=entry.get()
    l1.config(text="Welcom to FBS"+data)
b=tk.Button(root,text="submit", command=showdata)
b.grid(row=1,column=1)

root.mainloop()