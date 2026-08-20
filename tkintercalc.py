import tkinter as tk

root = tk.Tk()
a = tk.Entry(root)
a.pack()
b = tk.Entry(root)
b.pack()

result = tk.Label(root, text="")
result.pack()

def calculate(op):
    x = int(a.get())
    y = int(b.get())

    if op == "+":
        ans = x + y
    elif op == "-":
        ans = x - y
  
    result.config(text=ans)

tk.Button(root, text="+", command=lambda: calculate("+")).pack()
tk.Button(root, text="-", command=lambda: calculate("-")).pack()

root.mainloop()
