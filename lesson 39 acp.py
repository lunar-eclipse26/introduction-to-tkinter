from tkinter import *
def solve():
    try:
        n1 = float(number_1_entry.get())
        n2 = float(number_2_entry.get())
        label_answer.config(text=str(n1 * n2))
    except ValueError:
        label_answer.config(text="Numbers only!")
root = Tk()
root.title('a calculator but not really')
root.geometry('400x300')
label = Label(text="WELCOME :D", fg="white", bg="#02d37c", width=300)
label.pack()
instruction_label = Label(text="enter a number in each box so the ai has to suffer and do math", bg="#056bd7")
instruction_label.pack()
number_1_entry = Entry(root)
number_1_entry.pack()
number_2_entry = Entry(root)
number_2_entry.pack()
button = Button(root, text="solve!", command=solve)
button.pack()
label_answer = Label(root, text="", bg="#E24141")
label_answer.pack()
root.mainloop()