
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("350x450")
root.resizable(False, False)
root.configure(bg="#222222")

# Display
entry = tk.Entry(
    root,
    font=("Arial", 24),
    justify="right",
    bd=10,
    relief="sunken"
)
entry.pack(fill="both", padx=10, pady=15, ipady=10)

# Button click function
def click(value):
    entry.insert(tk.END, value)

# Clear function
def clear():
    entry.delete(0, tk.END)

# Calculate function
def calculate():
    try:
        expression = entry.get()
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# Button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

# Create button frame
frame = tk.Frame(root, bg="#222222")
frame.pack(expand=True, fill="both", padx=10, pady=10)

# Generate buttons
for i, row in enumerate(buttons):
    for j, char in enumerate(row):

        if char == "=":
            command = calculate
            color = "#2196F3"
        else:
            command = lambda x=char: click(x)
            color = "#444444"

        btn = tk.Button(
            frame,
            text=char,
            font=("Arial", 18, "bold"),
            bg=color,
            fg="white",
            command=command
        )

        btn.grid(
            row=i,
            column=j,
            sticky="nsew",
            padx=5,
            pady=5
        )

# Clear button
clear_btn = tk.Button(
    frame,
    text="C",
    font=("Arial", 18, "bold"),
    bg="#F44336",
    fg="white",
    command=clear
)
clear_btn.grid(row=4, column=0, columnspan=4,
               sticky="nsew", padx=5, pady=5)

# Configure grid
for i in range(5):
    frame.rowconfigure(i, weight=1)

for j in range(4):
    frame.columnconfigure(j, weight=1)

# Run application
root.mainloop()
