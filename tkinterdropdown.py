import tkinter as tk

root = tk.Tk()

city = tk.StringVar()
city.set("Select City")

cities = ["Ahmedabad", "Mumbai", "Delhi", "Pune", "Surat"]

dropdown = tk.OptionMenu(root, city, *cities)
dropdown.pack()

root.mainloop()