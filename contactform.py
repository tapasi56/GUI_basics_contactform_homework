from tkinter import *

page = Tk()
page.title("Contact Form")
page.geometry("200x200")

row_0 = Label(page, text="Name")
row_0.grid(row = 0, column= 0)

row_0_entry= Entry(page, width= 20)
row_0_entry.grid(row= 0, column= 1)

row_1 = Label(page, text="Email")
row_1.grid(row=1, column=0)

row_1_entry = Entry(page, width= 20)
row_1_entry.grid(row=1, column=1)

row_2 = Label(page, text= "Phone")
row_2.grid(row=2, column= 0)

row_2_entry = Entry(page, width= 20)
row_2_entry.grid(row=2, column=1)

row_3 = Button(page, text= "Save", bd = 5, bg = 'green')
row_3.grid(row=3, columnspan=2)

page.mainloop()