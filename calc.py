import tkinter as tk
import math

root = tk.Tk()
root.title("Calculator")
root.geometry("320x420")

expression = ""

# ---------- Functions ----------
def press(value):
    global expression
    expression += str(value)
    display.delete(0, tk.END)
    display.insert(0, expression)

def clear():
    global expression
    expression = ""
    display.delete(0, tk.END)

def calculate():
    global expression
    try:
        result = eval(expression)
        display.delete(0, tk.END)
        display.insert(0, result)
        expression = str(result)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")
        expression = ""

def scientific(func):
    global expression
    try:
        value = float(expression)
        if func == "sin":
            result = math.sin(value)
        elif func == "cos":
            result = math.cos(value)
        elif func == "sqrt":
            result = math.sqrt(value)

        display.delete(0, tk.END)
        display.insert(0, result)
        expression = str(result)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")
        expression = ""

# ---------- Keyboard Support ----------
def key_press(event):
    if event.char in "0123456789+-*/.":
        press(event.char)
    elif event.keysym == "Return":
        calculate()
    elif event.keysym == "BackSpace":
        clear()

root.bind("<Key>", key_press)

# ---------- Display ----------
display = tk.Entry(root, font=("Arial", 18), justify="right")
display.pack(fill="x", padx=10, pady=10)

# ---------- Buttons ----------
btns = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]

frame = tk.Frame(root)
frame.pack()

row = col = 0
for b in btns:
    action = calculate if b == "=" else lambda x=b: press(x)
    tk.Button(frame, text=b, width=6, height=2, command=action)\
        .grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col == 4:
        col = 0
        row += 1

# ---------- Scientific Buttons ----------
sci = tk.Frame(root)
sci.pack(pady=10)

tk.Button(sci, text="sin", width=6, command=lambda: scientific("sin")).grid(row=0, column=0)
tk.Button(sci, text="cos", width=6, command=lambda: scientific("cos")).grid(row=0, column=1)
tk.Button(sci, text="√", width=6, command=lambda: scientific("sqrt")).grid(row=0, column=2)
tk.Button(sci, text="C", width=6, command=clear).grid(row=0, column=3)

root.mainloop()
