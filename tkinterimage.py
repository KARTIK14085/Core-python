import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk()

img = Image.open("miles.jpg")
img = ImageTk.PhotoImage(img)

tk.Label(root, image=img).pack()

root.mainloop()