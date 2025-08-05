from tkinter import *
from PIL import Image, ImageTk # Converting .avif image format to 

window = Tk() # Initiates a Window
window.geometry("500x500")
window.title("Diabetes Readmission Predictor")
logo = PhotoImage(file=r"E:\ML_projects\Diabetes-Readmission\assets\icon.png")
window.iconphoto(True,logo)
window.config(background ="#91c6c9")

pic = Image.open(r"E:\ML_projects\Diabetes-Readmission\assets\Pic1.avif")
pic = pic.resize((200,200))
pic = ImageTk.PhotoImage(pic) # Pic in avif format
pic = Label(window, image=pic)
pic.pack()

text1 = Label(window,text= "Diabetes Predictor",
               font=('Times New Roman', 24, "bold"),
               fg ='#946025', #fg = fpreground - text 
               bg = "#91c6c9",
               image = pic) # compund keep text at diff position 
text1.pack()


# labels.place(x=0, y=0)
window.mainloop()


