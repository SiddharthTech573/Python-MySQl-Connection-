#GUI-event-Searching records
from tkinter import*
#object on class Tk
window=Tk()
window.title('Emp Detail Search')
window.geometry('525x200')

header=Label(window,width=20,text='Search Emp Deatil',fg='white',bg='blue',font='sans 12 bold')
sr=Label(window,width=20,text='Enter ecode:',bg='Yellow')
txt1=Entry(window,width=20)
sr.grid(column=0,row=0)
txt1.grid(column=1,row=0)

def Clicked():
    import mysql.connector as sql
    import pandas as pd
    db_connection=sql.connect(host='localhost',database='alluniversity',user='root',password='')
    db_cursor=db_connection.cursor()
    t1=txt1.get()

    ch=pd.read_sql("SELECT *FROM emp WHERE ecode like '%{}%' ".format(t1),con=db_connection)
    db_connection.commit()
    lb=Label(window,text=ch,width=50,font='sans 14 bold',bg='skyblue').grid(column=0,row=4,columnspan=6,sticky='nsew')

    cls=Button(window,text='Close window',width=20,bg='red',fg='white',command=exit)
    cls.grid(column=3,row=5)

btn=Button(window,text='Search Record',width=20,bg='blue',fg='white',command=Clicked)
btn.grid(column=1,row=2)
window.mainloop()
                   
                   
    
