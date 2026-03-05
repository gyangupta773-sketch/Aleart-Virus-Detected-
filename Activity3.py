from tkinter import *
from PIL import messagebox

root = Tk()
root.geometry('400x400')

def msg():
    messagebox.showwarning("Alert", "Stop! Virus detected!" )

button = Button(root, text = "Scan for virus", command = msg)
button.place(x=150, y=180)

root.mainloop()

