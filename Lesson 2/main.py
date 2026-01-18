from tkinter import *

Screen = Tk()
Screen.title("Book Inventory")
Screen.geometry("450x300")
Screen.configure(bg="lightblue")

Book_Title = Label(Screen, text = "Book Title  ").place(x = 20, y = 20)
Book_Entry = Entry(Screen, width = 30).place(x = 150, y = 20)

Author = Label(Screen, text = "Author  ").place(x = 20, y = 60)
Author_Entry = Entry(Screen, width = 30).place(x = 150, y = 60)

Price = Label(Screen, text = "Price  ").place(x = 20, y = 100)
Price_Entry = Entry(Screen, width = 30).place(x = 150, y = 100)

Save_Button = Button(Screen, text = "Save Book").place(x = 150, y = 140)

Screen.mainloop()