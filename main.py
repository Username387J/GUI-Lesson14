from tkinter import *
import tkinter.font as font
root=Tk()
root.geometry("400x400")
root.title("Lesson 14 Challenge")


def change():
    cm=cmentry.get()
    inchnum=int(cm)*0.4
    anslabel.config(text=str(cm)+"cm in inches is"+str(inchnum))


    

titlelabel=Label(root,text="Centimetres to inches converter")
titlelabel.place(x=105,y=55)

anslabel=Label(root)
anslabel.place(x=85,y=150)


cmentry=Entry(root,width=20)
cmentry.place(x=100,y=85)

changeButton=Button(root,text="CONVERT",command=change)
changeButton.place(x=75,y=125)


root.mainloop()