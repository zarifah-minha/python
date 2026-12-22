from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Virus Detection")
window.geometry("200x200")

def msg():
    messagebox.showwarning("Alert","Stop! Virus Found")

btn = Button(text="Scan for virus", command=msg)
btn.pack()

window.mainloop()