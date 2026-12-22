from tkinter import *

window = Tk()
window.title("Main Window")
window.geometry("400x300")

def topwin():
    top = Toplevel()
    top.title("Toplevel Window")
    top.geometry("200x200")

    label = Label(top,text="This is a toplevel window")
    label.pack()

    top.mainloop()

lbl = Label(window,text="This is the main window")
btn = Button(window,text="Click here to open another window",command=topwin)

lbl.pack()
btn.pack()

window.mainloop()