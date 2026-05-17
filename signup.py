from tkinter import*
from tkinter import messagebox
from tkinter import ttk
from PIL import ImageTk
from tkcalendar import DateEntry
import datetime
import tkinter as tk
import sqlite3

def clear():
    emailEntry.delete(0,END)
    usernameEntry.delete(0,END)
    passwordEntry.delete(0,END)
    confirmEntry.delete(0,END)
    securityEntry.delete(0,END)
    addEntry.delete(0,END)
    phnEntry.delete(0,END)
    AdEntry.delete(0,END)
    nationEntry.delete(0,END)
    check.set(0)

def connect_database():
    security=securityEntry.get()
    dob=dobEntry.get()
    
    if emailEntry.get()=='' or usernameEntry.get()=='' or passwordEntry.get()=='' or confirmEntry.get()=='' or security=='' or securityEntry.get()=='' or dob=='' or phnEntry.get()=='' or AdEntry.get()=='' or addEntry.get()=='' or gender.get()=='' or nationEntry.get()=='': 
        messagebox.showerror('Error','All Fields Are Required')

    elif not emailEntry.get().endswith('@gmail.com') or emailEntry.get().endswith('@email.com'):
        messagebox.showerror('Error', 'Email must end with @gmail.com')

    elif ' ' in usernameEntry.get():
        messagebox.showerror('Error', 'Username should not contain spaces')
        
    elif passwordEntry.get()!=confirmEntry.get(): 
        messagebox.showerror('Error','Password Mismatch')

    elif len(phnEntry.get())!= 10 or not (phnEntry.get()).isdigit():
        messagebox.showerror('Error', 'Invalid Phone Number')        

    elif len(AdEntry.get())!= 12 or not (AdEntry.get()).isdigit():
        messagebox.showerror('Error', 'Invalid Aadhar Number')
        
    elif check.get()==0:
        messagebox.showerror('Error','Please Accept Term & Conditions')
        
    else:
        try:
            con=sqlite3.connect('userdata.db')
            mycursor=con.cursor()
            
            query = 'CREATE TABLE IF NOT EXISTS data(id INTEGER PRIMARY KEY AUTOINCREMENT, email VARCHAR(50), username VARCHAR(100), password VARCHAR(20), security VARCHAR(50), DOB VARCHAR(20), address VARCHAR(100), phone VARCHAR(10), aadhar VARCHAR(12), gender VARCHAR(6), nation VARCHAR(20))'
            mycursor.execute(query)
            
            
            query='SELECT * FROM data WHERE username=?'
            mycursor.execute(query,(usernameEntry.get(),))
            row=mycursor.fetchone()
        
            if row is not None:
                messagebox.showerror('Error','Username Already Exists')
                
            else:
                query='INSERT INTO data(email,username,password,security,DOB,address,phone,aadhar,gender,nation)values(?,?,?,?,?,?,?,?,?,?)'
                mycursor.execute(query,(emailEntry.get(), usernameEntry.get(), passwordEntry.get(), security, dob, addEntry.get(), phnEntry.get(), AdEntry.get(), gender.get(), nationEntry.get()))
                
                con.commit()
                con.close()
                
                messagebox.showinfo('Success', 'Registration is Successfully')
                
                clear()   
                
                signup_window.destroy()
                import signin
            
        except:
            messagebox.showerror('Error','Database Connectivity Issue, Please Try Again')
            return
          
def hide():
    openeye.config(file='closeye.png')
    passwordEntry.config(show='*')
    eyeButton.config(command=show)
    
def show():
    openeye.config(file='openeye.png')
    passwordEntry.config(show='')
    eyeButton.config(command=hide)
    
def hideen():
    openeye1.config(file='closeye1.png')
    confirmEntry.config(show='*')
    eyeButton1.config(command=openi)
    
def openi():
    openeye1.config(file='openeye1.png')
    confirmEntry.config(show='')
    eyeButton1.config(command=hideen)

def email_enter(event):
    if emailEntry.get()=='Email':
        emailEntry.delete(0,END)

def user_enter(event):
    if usernameEntry.get()=='Username':
        usernameEntry.delete(0,END)
        
def password_enter(event):
    if passwordEntry.get()=='Password':
        passwordEntry.delete(0,END)

def confirm_enter(event):
    if confirmEntry .get()=='Confirm Password':
        confirmEntry.delete(0,END)

def security_enter(event):
    if securityEntry.get()=='security question?':
        securityEntry.delete(0,END)

def address_enter(event):
    if addEntry.get()=='Address':
        addEntry.delete(0,END)

def phn_enter(event):
    if phnEntry.get()=='Phone No.':
        phnEntry.delete(0,END)

def Ad_enter(event):
    if AdEntry.get()=='Aadhar No.':
        AdEntry.delete(0,END)

def nation_enter(event):
    if nationEntry.get()=='Nation':
        nationEntry.delete(0,END)
        
def login_page():
    signup_window.destroy()
    import signin

signup_window=Tk()
signup_window.geometry('1056x660+50+50')
signup_window.resizable(0,0)
signup_window.title('Singup Page')

background=ImageTk.PhotoImage(file='create.jpg')
bgLabel=Label(signup_window,image=background)
bgLabel.place(x=0,y=0)

heading=Label(signup_window,text='CREATE AN ACCOUNT',font=('Microsoft Yahie UI Light',19,'bold underline'),bg='#b4dcf5',fg='SpringGreen4')
heading.place(x=705,y=30)

emailEntry=Entry(signup_window,width=35,font=('Microsoft Yahei UI Light',10,'bold'),bd=0,fg='black',bg='white')
emailEntry.place(x=705,y=75)
emailEntry.insert(0,'Email')
emailEntry.bind('<FocusIn>',email_enter )
frame1=Frame(signup_window,width=280,height=2,bg='SpringGreen4')
frame1.place(x=705,y=100) 

usernameEntry=Entry(signup_window,width=35,font=('Microsoft Yahei UI Light',10,'bold'),bd=0,fg='black',bg='white')
usernameEntry.place(x=705,y=110)
usernameEntry.insert(0,'Username')
usernameEntry.bind('<FocusIn>',user_enter )
frame2=Frame(signup_window,width=280,height=2,bg='SpringGreen4')
frame2.place(x=705,y=135) 

passwordEntry=Entry(signup_window,width=35,font=('Microsoft Yahei UI Light',10,'bold'),bd=00,fg='black',bg='white')
passwordEntry.place(x=705,y=155)
passwordEntry.insert(0,'Password')
passwordEntry.bind('<FocusIn>',password_enter )
frame3=Frame(signup_window,width=280,height=2,bg='SpringGreen4')
frame3.place(x=705,y=180) 

openeye=PhotoImage(file='openeye.png')
eyeButton=Button(signup_window,image=openeye,bd=0,bg='white',activebackground='white',cursor='hand2',command=hide)
eyeButton.place(x=960,y=150)

confirmEntry=Entry(signup_window,width=35,font=('Microsoft Yahei UI Light',10,'bold'),bd=0,fg='black',bg='white')
confirmEntry.place(x=705,y=195)
confirmEntry.insert(0,'Confirm Password')
confirmEntry.bind('<FocusIn>',confirm_enter)
frame4=Frame(signup_window,width=280,height=2,bg='SpringGreen4')
frame4.place(x=705,y=220) 

openeye1=PhotoImage(file='openeye1.png')
eyeButton1=Button(signup_window,image=openeye1,bd=0,bg='white',activebackground='white',cursor='hand2',command=hideen)
eyeButton1.place(x=960,y=190)

global security
tk.Label(signup_window, text='Security Question:', font=('Arial', 10, 'bold'), bg='white', fg='black', cursor='hand2').place(x=705, y=225)
security=ttk.Combobox(signup_window,state='readonly',font=('Arial', 10, 'bold'),width=37)
security['value']=('',"fav.pet","fav.car","fav.colour","fav.food","fav.flower","fav.teacher")
security.current(0)
security.place(x=705,y=245)

securityEntry=Entry(signup_window,width=35,font=('Microsoft Yahei UI Light',10,'bold'),bd=0,fg='black',bg='white')
securityEntry.place(x=705,y=275)
securityEntry.insert(0,'security question?')
securityEntry.bind('<FocusIn>',security_enter)
frame4=Frame(signup_window,width=280,height=2,bg='SpringGreen4')
frame4.place(x=705,y=300) 

tk.Label(signup_window, text='Date Of Birth:', font=('Arial', 10, 'bold'), bg='white', fg='black', cursor='hand2').place(x=705, y=305)
global dobEntry
current_date = datetime.datetime.now().date()
dobEntry = DateEntry(signup_window, width=37, bg='white', font=('Arial', 10, 'bold'), bd=0)
dobEntry.set_date(current_date)
dobEntry.place(x=705, y=325)

addEntry=Entry(signup_window,width=35,font=('Microsoft Yahei UI Light',10,'bold'),bd=00,fg='black',bg='white')
addEntry.place(x=705,y=350)
addEntry.insert(0,'Address')
addEntry.bind('<FocusIn>',address_enter )
frame3=Frame(signup_window,width=280,height=2,bg='SpringGreen4')
frame3.place(x=705,y=375) 

phnEntry=Entry(signup_window,width=35,font=('Microsoft Yahei UI Light',10,'bold'),bd=00,fg='black',bg='white')
phnEntry.place(x=705,y=380)
phnEntry.insert(0,'Phone No.')
phnEntry.bind('<FocusIn>',phn_enter )
frame3=Frame(signup_window,width=280,height=2,bg='SpringGreen4')
frame3.place(x=705,y=405) 

AdEntry=Entry(signup_window,width=35,font=('Microsoft Yahei UI Light',10,'bold'),bd=00,fg='black',bg='white')
AdEntry.place(x=705,y=410)
AdEntry.insert(0,'Aadhar No.')
AdEntry.bind('<FocusIn>',Ad_enter )
frame3=Frame(signup_window,width=280,height=2,bg='SpringGreen4')
frame3.place(x=705,y=435) 
        
global gender
tk.Label(signup_window, text='Gender:', font=('Arial', 10, 'bold'), bg='white', fg='black', cursor='hand2').place(x=705, y=440)
gender=ttk.Combobox(signup_window,state='readonly',font=('Arial', 10, 'bold'),width=37)
gender['value']=('',"Male","Female","Other")
gender.current(0)
gender.place(x=705,y=460)

nationEntry=Entry(signup_window,width=35,font=('Microsoft Yahei UI Light',10,'bold'),bd=00,fg='black',bg='white')
nationEntry.place(x=705,y=485)
nationEntry.insert(0,'Nation')
nationEntry.bind('<FocusIn>',nation_enter )
frame3=Frame(signup_window,width=280,height=2,bg='SpringGreen4')
frame3.place(x=705,y=510) 

check=IntVar()
termsandcondition=Checkbutton(signup_window,text='I agree to the Term & Conditions',font=('Microsoft Yahei UI Light',10,'bold'),fg='firebrick1',bg='white',activebackground='white',activeforeground='SpringGreen4',cursor='hand2',variable=check)
termsandcondition.place(x=715,y=520)

signupButton=Button(signup_window,text='SignUp',font=('Open Sans',15,'bold'),bd=0,cursor='hand2',bg='firebrick1',fg='white',activebackground='white',activeforeground='SpringGreen4',width=15,command=connect_database)
signupButton.place(x=750,y=550)

alreadyaccounts=Label(signup_window,text="Already have an account?",font=('Open Sans','12','bold'),bg='#92caed',fg='firebrick1')
alreadyaccounts.place(x=705,y=600)

loginButton=Button(signup_window,text='Log In',font=('Open Sans',12,'bold underline'),bg='#92caed',fg='blue',bd=0,cursor='hand2',activebackground='white',activeforeground='SpringGreen4',command=login_page)
loginButton.place(x=910,y=598)

signup_window.mainloop()
