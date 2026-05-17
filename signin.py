from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from PIL import ImageTk
import sqlite3

#Functionality Part

def forget_pass():
    def change_password():
        if user_entry.get()=='' or newpass_entry.get()=='' or confirmpass_entry.get()=='' or security_entry.get()=='':
            messagebox.showerror('Error','All Fields Are Required',parent=window)
            
        elif newpass_entry.get()!=confirmpass_entry.get():
            messagebox.showerror('Error','Password And Confirm Password Are not Matching',parent=window)
            
        else:
            try:
                con=sqlite3.connect('userdata.db')
                mycursor=con.cursor()
                
                query='SELECT * FROM data WHERE username=? AND security=?'
                mycursor.execute(query,(user_entry.get(),security_entry.get(),)) 
                row=mycursor.fetchone()
            
                if row is None:
                    messagebox.showerror('Error','Incorrect Username OR Security Question',parent=window)
                
                else:
                    query='UPDATE data SET password=? WHERE username=? AND security=?'
                    mycursor.execute(query,(newpass_entry.get(),user_entry.get(),security_entry.get()))
                    con.commit()
                    con.close()
                    messagebox.showinfo('Sucess','Password Is Reset, Please LogIn With New Password',parent=window)
                    window.destroy()
                
            except:
                messagebox.showerror('Error','Connection is not established try again',parent=window)            
    
    window=Toplevel()
    window.title('Change Password')
    window.resizable(0, 0)
    
    bgPic=ImageTk.PhotoImage(file='medi.jpg')
    bgLabel=Label(window,image=bgPic)
    bgLabel.grid()
    
    heading_label=Label(window,text='RESET PASSWORD',font=('arial',18,'bold'),bg='#d0f9ff',fg='red')
    heading_label.place(x=135,y=230)
    
    userlabel=Label(window,text='Username',font=('arial',13,'bold'),bg='#d0f9ff',fg='blue')
    userlabel.place(x=120,y=280)
    user_entry=Entry(window,width=30,fg='black',bg='#d0f9ff',font=('arial',11,'bold'),bd=0)
    user_entry.place(x=120,y=310)
    Frame(window,width=250,height=2,bg='blue').place(x=120,y=328)

    global security
    tk.Label(window, text='Security Question:', font=('arial', 13, 'bold'), bg='#d0f9ff', fg='blue').place(x=120, y=340)
    security=ttk.Combobox(window,state='readonly',font=('Arial', 10, 'bold'),width=32)
    security['value']=('',"fav.pet","fav.car","fav.colour","fav.food","fav.flower","fav.teacher")
    security.current(0)
    security.place(x=120,y=370)

    
    securitylabel=Label(window,text='Security Question',font=('arial',13,'bold'),bg='#d0f9ff',fg='blue')
    securitylabel.place(x=120,y=400)
    security_entry=Entry(window,width=30,fg='black',bg='#d0f9ff',font=('arial',11,'bold'),bd=0)
    security_entry.place(x=120,y=430)
    Frame(window,width=250,height=2,bg='blue').place(x=120,y=448)

    passwordlabel=Label(window,text='New Password',font=('arial',13,'bold'),bg='#d0f9ff',fg='blue')
    passwordlabel.place(x=120,y=460)
    newpass_entry=Entry(window,width=30,fg='black',bg='#d0f9ff',font=('arial',11,'bold'),bd=0)
    newpass_entry.place(x=120,y=490)
    Frame(window,width=250,height=2,bg='blue').place(x=120,y=508)
    
    confirmlabel=Label(window,text='Confirm Password',font=('arial',13,'bold'),bg='#d0f9ff',fg='blue')
    confirmlabel.place(x=120,y=520)
    confirmpass_entry=Entry(window,width=30,fg='black',bg='#d0f9ff',font=('arial',11,'bold'),bd=0)
    confirmpass_entry.place(x=120,y=550)
    Frame(window,width=250,height=2,bg='blue').place(x=120,y=568)
    
    submitButton=Button(window,text='Submit',bd=0,bg='SpringGreen4',fg='white',font=('Open Sans','16','bold'),width=19,cursor='hand2',activebackground='#d0f9ff',activeforeground='red',command=change_password)
    submitButton.place(x=120,y=580)
    
    window.mainloop()

def login_user():
    if usernameEntry.get()=='' or passwordEntry.get()=='':
        messagebox.showerror('Error','All Fields Are Required')

    elif ' ' in usernameEntry.get():
        messagebox.showerror('Error', 'Username should not contain spaces')
        
    else:
        try:
            con=sqlite3.connect('userdata.db')
            mycursor=con.cursor()
            
        except:
            messagebox.showerror('Error','Connection is not established try again')
            return
        
        
        
        query='SELECT * FROM data WHERE username=? and password=?'
        mycursor.execute(query,(usernameEntry.get(),passwordEntry.get()))
        row=mycursor.fetchone()
        
        if row is None:
            messagebox.showerror('Error','Invalid Username OR Password')
            
        else:
            messagebox.showinfo('Welcome','Login is Sucessful')
            con.close()
        
            login_window.destroy()
            import main_final
            
def signup_page():
    login_window.destroy()
    import signup

def hide():
    openeye.config(file='closeye.png')
    passwordEntry.config(show='*')
    eyeButton.config(command=show)
    
def show():
    openeye.config(file='openeye.png')
    passwordEntry.config(show='')
    eyeButton.config(command=hide)
    
def user_enter(event):
    if usernameEntry.get()=='Username':
        usernameEntry.delete(0,END)
        
def password_enter(event):
    if passwordEntry.get()=='Password':
        passwordEntry.delete(0,END)

#Admin Button,
def admin():
    
    
    def sns():
        #Create Window
        admin_window = tk.Toplevel()
        admin_window.geometry("880x550+200+200")
        admin_window.title('ADMIN LOGIN')
        admin_window.resizable(0, 0)
            
        #Background Image
        bg_image = ImageTk.PhotoImage(file='admin.jpg')
        bg_label = tk.Label(admin_window, image=bg_image)
        bg_label.image = bg_image
        bg_label.grid()
            
            
        #Heading Admin login
        heading_label=Label(admin_window,text='ADMIN LOGIN',font=('arial',20,'bold underline'),bg='#f7f6f1',fg='red')
        heading_label.place(x=370,y=10)
        
        #Entry Point ADMIN ID
        tk.Label(admin_window, text='ID:', font=('Arial', 15, 'bold'),bg='#f7f6f1').place(x=395, y=345)
        admin_id = tk.Entry(admin_window, width=10, font=('Arial', 15, 'bold'),bg='#f7f6f1',bd=0,fg='black',background='#f7f6f1')
        admin_id.place(x=430, y=345)
        tk.Frame(admin_window, width=100, height=2, bg='black').place(x=430, y=371)
        
        #Entry Point ADMIN PASSWORD
        tk.Label(admin_window, text='PASSWORD:', font=('Arial', 15, 'bold'),bg='#f7f6f1').place(x=300, y=400)
        admin_password = tk.Entry(admin_window, width=10, font=('Arial', 15, 'bold'),bg='#f7f6f1',bd=0,fg='black',background='#f7f6f1')
        admin_password.place(x=430, y=400)
        tk.Frame(admin_window, width=100, height=2, bg='black').place(x=430, y=425)

        def admin_login():
            
            #Check Id PASSWORD
            id=admin_id.get()
            password=admin_password.get()
        
            if id=='SNS' and password=='1202':
                        
                #Create Window
                admin_window = tk.Toplevel()
                admin_window.geometry("880x550+150+150")
                admin_window.title('ADMIN ACCESS')
                admin_window.resizable(0, 0)
                        
                #Background Image
                bg_image = ImageTk.PhotoImage(file='AdminPage.jpg')
                bg_label = tk.Label(admin_window, image=bg_image)
                bg_label.image = bg_image
                bg_label.grid()
                
                def show_user():
                    # Create Window
                    user_window = tk.Toplevel()
                    user_window.geometry("1000x600")
                    user_window.title('SHOW USER')
                    user_window.resizable(0, 0)
        
                    # Frame for displaying user data
                    data_frame = Frame(user_window, bd=15, relief=RIDGE, bg='SpringGreen4')
                    data_frame.place(width=1000, height=600)
    
                    # Create a Treeview widget to display all users
                    columns = ("ID", "Email", "Username", "Password", "Security Question")
                    user_tree = ttk.Treeview(data_frame, columns=columns, show='headings')
                    user_tree.heading("ID", text="ID")
                    user_tree.heading("Email", text="Email")
                    user_tree.heading("Username", text="Username")
                    user_tree.heading("Password", text="Password")
                    user_tree.heading("Security Question", text="Security Question")
                    user_tree.column("ID", anchor=CENTER, width=100)
                    user_tree.column("Email", anchor=CENTER, width=180)
                    user_tree.column("Username", anchor=CENTER, width=120)
                    user_tree.column("Password", anchor=CENTER, width=120)
                    user_tree.column("Security Question", anchor=CENTER, width=200)
                    user_tree.pack(fill=BOTH, expand=True)
    
                    # Populate the Treeview with all user data
                    try:
                        con = sqlite3.connect('userdata.db')
                        cursor = con.cursor()
                        cursor.execute('SELECT * FROM data')
                        users = cursor.fetchall()
        
                        for user in users:
                            user_tree.insert("", "end", values=user)
        
                        con.close()
                    except:
                        messagebox.showerror("Error", "Database Connectivity Error")
    
                    # Add scrollbar to Treeview
                    scrollbar = ttk.Scrollbar(data_frame, orient=VERTICAL, command=user_tree.yview)
                    user_tree.configure(yscroll=scrollbar.set)
                    scrollbar.pack(side=RIGHT, fill=Y)                 
                
                def del_user():
                    
                    #Create Window
                    del_user_window = tk.Toplevel()
                    del_user_window.geometry("880x550+150+150")
                    del_user_window.title('SHOW USER')
                    del_user_window.resizable(0, 0)
                            
                    #Background Image
                    bg_image = ImageTk.PhotoImage(file='DelteUser.jpg')
                    bg_label = tk.Label(del_user_window, image=bg_image)
                    bg_label.image = bg_image
                    bg_label.grid()
                    
                    #Entry username
                    tk.Label(del_user_window, text='USER NAME:', font=('Arial', 15, 'bold'),bg='#e7e7e7').place(x=290, y=50)
                    user_id_entry = tk.Entry(del_user_window, width=20, font=('Arial', 15, 'bold'),bg='#e7e7e7',bd=0,fg='black',background='#e7e7e7')
                    user_id_entry.place(x=425, y=50)
                    tk.Frame(del_user_window, width=220, height=2, bg='black').place(x=425, y=74)
                
                    #Update DataBase 
                    def remove():
                        user_id = user_id_entry.get()
                        

                        if user_id == '':
                            messagebox.showerror('Error', 'All Fields Are Required')
                            return

                        else:
                            try:
                                # Connect to the admit.db database
                                con_user = sqlite3.connect('userdata.db')
                                mycursor_user = con_user.cursor()

                                mycursor_user.execute('SELECT * FROM data WHERE username=?', (user_id,))
                                user_data = mycursor_user.fetchone()

                                if user_data:
                                    # Update status, patient ID, and bed in admit.db
                                    mycursor_user.execute('UPDATE data SET username=? WHERE username=?', ('REMOVED', user_id))
                                    
                                    con_user.commit()
                                    con_user.close()


                                    messagebox.showwarning('Warning', 'USER REMOVED')
                                    messagebox.showinfo('Success', 'USER REMOVED')
                                    

                                else:
                                    messagebox.showerror('Error', 'USER ID not found')

                            except :
                                messagebox.showerror('Error', 'Database Connectivity Error')

                            user_id_entry.delete(0,tk.END)
                   
                    
                    
                    #SEARCH USER Button
                    admin_login_Button=Button(del_user_window,text='🔍',font=('Open Sans',20,'bold'),fg='black',bg='#e7e7e7',activebackground='#e7e7e7',activeforeground='SpringGreen4',cursor='hand2',bd=0,command=remove)
                    admin_login_Button.place(x=600,y=30)
                
                
                
                #SHOW USER Button
                admin_login_Button=Button(admin_window,text='SHOW USER',font=('Open Sans',15,'bold underline'),fg='red',bg='#b7ddf4',activebackground='#b7ddf4',activeforeground='SpringGreen4',cursor='hand2',bd=0,command=show_user)
                admin_login_Button.place(x=50,y=445) 
                
                #DELETE USER Button
                admin_login_Button=Button(admin_window,text='DELETE USER',font=('Open Sans',15,'bold underline'),fg='red',bg='#b7ddf4',activebackground='#b7ddf4',activeforeground='SpringGreen4',cursor='hand2',bd=0,command=del_user)
                admin_login_Button.place(x=680,y=445) 
                
                
                admin_id.delete(0,tk.END)
                admin_password.delete(0,tk.END)
                
                
                
            else:
                messagebox.showerror('Error', 'ADMIN NOT FOUND')
                
                
            
            
    
        #ADMIN LOGIN Button
        admin_login_Button=Button(admin_window,text='LOGIN',font=('Open Sans',15,'bold'),fg='red',bg='#f7f6f1',activebackground='#f7f6f1',activeforeground='SpringGreen4',cursor='hand2',bd=0,command=admin_login)
        admin_login_Button.place(x=425,y=445)                
    
    #ADMIN Button
    adminButton=Button(login_window,text='ADMIN',font=('Open Sans',15,'bold underline'),fg='red',bg='#f0fbff',activebackground='#f0fbff',activeforeground='SpringGreen4',cursor='hand2',bd=0,command=sns)
    adminButton.place(x=66,y=115)

    
#GUI Part
login_window=Tk()
login_window.geometry('990x660+50+50')
login_window.resizable(0,0)
login_window.title('Login Page')

bgImage=ImageTk.PhotoImage(file='signim.jpg')
bgLabel=Label(login_window,image=bgImage)
bgLabel.place(x=0,y=0)

heading=Label(login_window,text='USER LOGIN',font=('Microsoft Yahie UI Light',15,'bold'),bg='white',fg='SpringGreen4')
heading.place(x=690,y=190)

usernameEntry=Entry(login_window,width=25,font=('Microsoft Yahie UI Light',10,'bold'),bd=0,fg='firebrick1')
usernameEntry.place(x=630,y=240)
usernameEntry.insert(0,'Username')
usernameEntry.bind('<FocusIn>',user_enter )
frame1=Frame(login_window,width=230,height=2,bg='SpringGreen4')
frame1.place(x=630,y=260) 

passwordEntry=Entry(login_window,width=25,font=('Microsoft Yahie UI Light',10,'bold'),bd=0,fg='firebrick1')
passwordEntry.place(x=630,y=280)
passwordEntry.insert(0,'Password')
passwordEntry.bind('<FocusIn>',password_enter )
frame2=Frame(login_window,width=230,height=2,bg='SpringGreen4')
frame2.place(x=630,y=300) 

openeye=PhotoImage(file='openeye.png')
eyeButton=Button(login_window,image=openeye,bd=0,bg='white',activebackground='white',cursor='hand2',command=hide)
eyeButton.place(x=830,y=270)

forgetButton = Button(login_window, text='Forget password?', bd=0, bg='white', activebackground='white', cursor='hand2',font=('Microsoft Yahie UI Light',10,'bold'),fg='firebrick1',activeforeground='SpringGreen4',command=forget_pass)
forgetButton.place(x=750, y=310)

loginButton=Button(login_window,text='Login',font=('Open Sans',16,'bold'),fg='white',bg='SpringGreen4',activeforeground='white',activebackground='SpringGreen4',cursor='hand2',bd=0,width=18,command=login_user)
loginButton.place(x=630,y=380)

orlabel=Label(login_window,text='--------------------------OR----------------------------',font=('Open Sans',10),fg='firebrick1',bg='white')
orlabel.place(x=630,y=420)

signuplabel=Label(login_window,text="Don't have an account?",bd=0,font=('Open Sans',10,'bold'),fg='firebrick1',bg='white')
signuplabel.place(x=630,y=450)

newaccountButton=Button(login_window,text='Create new one',font=('Open Sans',9,'bold underline'),fg='blue',bg='white',activeforeground='SpringGreen4',activebackground='white',cursor='hand2',bd=0,command=signup_page)
newaccountButton.place(x=780,y=450)

admin()

login_window.mainloop() 
