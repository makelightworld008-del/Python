from tkinter import*
from tkinter import filedialog

root = Tk()
root.title("My Text Editor")
root.geometry("500x400")

#create text area

text_box=Text(root,font=("Arial",14))
text_box.grid(row=1,column=0,columnspan=2,
              padx=10,pady=10,sticky="nsew")

#open file function
def open_file():
    filename=filedialog.askopenfilename()

    if filename:
        file=open(filename, "r")
        content=filename.read()
        file.close()

        text_box.delete("1.0",END)
        text_box.insert(END,content)

        root.title(filename)

#save file function
def save_file():

    filename=filedialog.asksaveasfilename(
        defaultextension=".text"
    )       

    if filename:
        content = text_box.get("1.0",END)

        file =open(filename,"w")
        file.write(content)
        file.close()
#createw button 
open_button=Button(
    root,text="open file",command=open_file
    )
open_button.grid(row=0,column=0,padx=10,pady=10)
save_button=Button(

root,text="save file",command=save_file
)
save_button.grid(row=0,column=1,padx=10,pady=10)   
root.mainloop()

