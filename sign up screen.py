from tkinter import *
from datetime import date
root = Tk()
root.title('notascam.com sign up menu')
root.geometry('400x300')
lbl = Label(text="hello", fg="white", bg="#072f5f", height = 1, width = 300)
name_lbl = Label(text="aight give us ur name", bg="#3895d3")
name_entry = Entry()
def display():
    name = name_entry.get()
    global Message
    message = "get scammed lol we just took ur youtube login fro-m ur name \nbtw the date is:"
    greet = "hello "+name+" oh and btw...\n"
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())
text_box = Text(height=3)
btn = Button(text="begin", command=display, height=1, bg="#1261a0", fg='white')
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()
root.mainloop()