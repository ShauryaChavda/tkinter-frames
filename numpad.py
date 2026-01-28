from tkinter import*
scr=Tk()
scr.title("Number Pad")
scr.geometry("250x300")
nums=[[9,6,3],[8,5,2],[7,4,1],["#",0,"*"]]
for i in range(4):
    scr.columnconfigure(i,weight=1,minsize=75)
    scr.rowconfigure(i,weight=1,minsize=50)
    for j in range(3):
        frame=Frame(master=scr,relief=SUNKEN,borderwidth=1)
        frame.grid(row=i,column=j)
        label=Label(master=frame,text=nums[i][j],bg="#d0efff")
        label.pack(padx=3,pady=3)
scr.mainloop()