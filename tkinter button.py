from tkinter import *
from tkinter import messagebox


root = Tk()
root.title("event Handling")
root.geometry("400x300")

#function for button clicks
def button_clicked():
    messagebox.shadowinfo("success","button clicked")

    #function for keyboard event 
def key_pressed(event):
        label.config(text="you pressed :" +event.char)

    # function for mouse click
def mouse_clicked(event):
        messagebox.showwarning("warning","mouse clicked")    

    #create label
label = Label(root,text="press any keyboard key") 
label.pack(pady=20)   

    #bind keyboard event
root.bind("<keyPress>",key_pressed)
    #bind mouse event
root.bind("<Button-1",mouse_clicked)

root.mainloop()
