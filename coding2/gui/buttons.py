from tkinter import *

root= Tk()

e = Entry(root, width = 50, borderwidth=5) #can also use bg fg
e.pack()
e.insert(0, "enter your name : ")

def myClick():
    hello = "hello " + e.get()
    myLabel = Label(root, text=hello)
    myLabel.pack()

myButton = Button(root, text ="click me!", padx =50 , pady = 50, command = myClick,fg = "blue")  #when u use a function usually us add parenthesis
                                                                                                              #well not here

myButton.pack()


root.mainloop()

