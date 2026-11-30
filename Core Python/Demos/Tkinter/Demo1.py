import tkinter as tk
root = tk.Tk()
root.title("This is my first GUI application")
root.geometry("500x600")
#tk.Label(root, text = "This is MY First Label", font=("Comic Sans MS"), bg="Yellow", fg="blue").pack()

tk.Label(root, text = "This is MY First Label", font=("Comic Sans MS",18,"bold"), bg="Yellow", fg="blue").pack
(side="left")
tk.Label(root, text = "This is MY First Label", font=("Comic Sans MS",18,"bold"), bg="Yellow", fg="blue").pack
(side="right")
tk.Label(root, text = "This is MY First Label", font=("Comic Sans MS",18,"bold"), bg="Yellow", fg="blue").pack
(side="Top")
tk.Label(root, text = "This is MY First Label", font=("Comic Sans MS",18,"bold"), bg="Yellow", fg="blue").pack
(side="Bottom")




root.mainloop()