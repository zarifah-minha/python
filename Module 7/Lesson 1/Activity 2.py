from tkinter import *
from datetime import date

window = Tk()
window.title("Getting started with widgets")
window.geometry("400x300")

lbl = Label(text="Hey there!", fg="white", bg="#3895D3", height=1, width=300)
lbl.pack()

name_lbl = Label(text="Full Name", bg="#2440A3")
name_lbl.pack()
name_entry = Entry()
name_entry.pack()

def display():
    name = name_entry.get()
    global message
    message = "Welcome to the Application! \nToday's Date:"
    greet = "Hello,"+name+"\n"
    text_box.insert(END,greet)
    text_box.insert(END,message)
    text_box.insert(END,date.today())

text_box = Text(height=3)
text_box.pack()

btn = Button(text="Begin",command=display, height=1, bg="#892794", fg="red")
btn.pack()

window.mainloop()

