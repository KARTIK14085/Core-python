import tkinter as tk

root = tk.Tk()
root.title("Registration")

tk.Label(root, text="Name").pack()
tk.Entry(root).pack()

tk.Label(root, text="Email").pack()
tk.Entry(root).pack()

tk.Label(root, text="Password").pack()
tk.Entry(root, show="*").pack()

tk.Button(root, text="Register").pack()

root.mainloop()