from tkinter import *

window = Tk()
window.title("LogIn App")
window.geometry("400x400")

frame = Frame(master=window,bg="#9F2626",height = 200, width=360)
frame.place(x=20,y=20)

lbl1 = Label(frame, text= "Full Name", bg="#E46868", fg="white", width=12)
lbl2 = Label(frame, text= "Email ID", bg="#E46868", fg="white", width=12)
lbl3 = Label(frame, text= "Password", bg="#E46868", fg="white", width=12)

name_entry = Entry(frame)
email_entry = Entry(frame)
pass_entry = Entry(frame)

lbl1.place(x=20,y=20)
name_entry.place(x=150,y=20)
lbl2.place(x=20,y=80)
email_entry.place(x=150,y=80)
lbl3.place(x=20,y=140)
pass_entry.place(x=150,y=140)

def display():
    name = name_entry.get()
    greet = "Hello," + name + "! \nCongratulations for logging in."
    textbox.insert(END,greet)

textbox = Text(bg = "#F3D5D5", fg="black")
textbox.place(y=250)

btn = Button(text = "Log in", command=display, bg="red")
btn.place(x=130,y=210)

window.mainloop()