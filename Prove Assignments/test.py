                                            # - beGUIn - #

# - W11, W12 & W13 Activity - #

import sqlite3
from tkinter import * # type: ignore
import tkinter as tk
import tkinter as ttk

# Data Bank from users:
class DataBank(): # Working

    def __init__(self): # Working
        self.conection = sqlite3.connect("bank.db")
        self.createTable()

    def createTable(self): # Working
        c = self.conection.cursor()

        c.execute("""Create table if not exists users (idstudent integer primary key autoincrement ,
                    name text, telephone text, email text, user text, password text)""")
        self.conection.commit()
        c.close()

# User options (insert, update, delete, search):
class Users(object): # Working

    def __init__(self, iduser = 0, name = "", phone = "", # Working
    email = "", user = "", password = ""):

        self.info = {}
        self.iduser = iduser
        self.name = name
        self.phone = phone
        self.email = email
        self.user = user
        self.password = password

    def insertUser(self): # Working

        databank = DataBank()
        try:
            c = databank.conection.cursor()

            c.execute(f"Insert into users (name, telephone, email, user, password) values (" + 
            f"{self.name}, {self.phone}, {self.email}, {self.user}, {self.password})" )

            databank.conection.commit()
            c.close()

            return "User successfully registered!"

        except:
            return "Data missing from registration!"

    def updateUser(self): # Working

        databank = DataBank()
        try:
            c = databank.conection.cursor()

            c.execute(f"Update users set name = {self.name}, telephone = {self.phone}," +
            f" email = {self.email}, user = {self.user}, password = {self.password}" +
            f" where iduser = {self.iduser}")

            databank.conection.commit()
            c.close()

            return "User updated successfully!"

        except:
            return "Error when updating user record!"

    def deleteUser(self): # Working

        databank = DataBank()
        try:
            c = databank.conection.cursor()

            c.execute(f"Delete from users where iduser = {self.iduser}")

            databank.conection.commit()
            c.close()

            return "User deleted successfully!"

        except:
            return "There was an error deleting the user!"

    def selectUser(self, iduser): # Working

        databank = DataBank()
        try:
            c = databank.conection.cursor()

            c.execute(f"Select * from users where iduser = {iduser}")

            for line in c:
                self.iduser = line[0]
                self.name = line[1]
                self.phone = line[2]
                self.email = line[3]
                self.user = line[4]
                self.password = line[5]

            c.close()

            return "Search successfully complete!"

        except:
            return "An error occurred while searching for the user!"

# Login code:
class Login: # Working

    def __init__(self, window=None): # Working
        self.font = ("Arial", "10")

        # - CONTAINERS TO EACH SECTION - #

        # Space 1
        self.container1 = Frame(window)
        self.container1["pady"] = 5
        self.container1.pack()

        # Space 2
        self.container2 = Frame(window)
        self.container2["padx"] = 20
        self.container2["pady"] = 5
        self.container2.pack()

        # Space 3
        self.container3 = Frame(window)
        self.container3["padx"] = 20
        self.container3["pady"] = 5
        self.container3.pack()

        # Space 4
        self.container4 = Frame(window)
        self.container4["padx"] = 20
        self.container4["pady"] = 5
        self.container4.pack()

        # Space 5
        self.container5 = Frame(window)
        self.container5["padx"] = 20
        self.container5["pady"] = 5
        self.container5.pack()

        # Space 6
        self.container6 = Frame(window)
        self.container6["padx"] = 10
        self.container6["pady"] = 5
        self.container6.pack()

        # Space 7
        self.container7 = Frame(window)
        self.container7["padx"] = 10
        self.container7["pady"] = 5
        self.container7.pack()

        # Space 8
        self.container8 = Frame(window)
        self.container8["padx"] = 10
        self.container8["pady"] = 5
        self.container8.pack()

        # Space 9
        self.container9 = Frame(window)
        self.container9["pady"] = 10
        self.container9.pack()

        # Space 10
        self.container10 = Frame(window)
        self.container10["pady"] = 5
        self.container10["padx"] = 10
        self.container10.pack()

        # - ENTER DATA - #

        # Enter data subtitle:
        self.title = Label(self.container1, text="Enter your data: ")
        self.title["font"] = ("Calibri", "12", "bold")
        self.title.pack()

        # Text "ID Student":
        self.lbliduser = Label(self.container2,
        text="ID Student: ", font=self.font, width=10)
        self.lbliduser.pack(side=LEFT)

        # Entry "ID Student":
        self.txtiduser = Entry(self.container2)
        self.txtiduser["width"] = 12
        self.txtiduser["font"] = self.font
        self.txtiduser.pack(side=LEFT)

        # Search Button:
        self.btnSearch = Button(self.container2, text="Search",
        font=self.font, width=10)
        self.btnSearch["command"] = self.searchUser
        self.btnSearch.pack(side=RIGHT)

        # Name section:
        self.lblname = Label(self.container3, text="Name: ",
        font=self.font, width=10)
        self.lblname.pack(side=LEFT)

        # Entry "Name":
        self.txtname = Entry(self.container3)
        self.txtname["width"] = 25
        self.txtname["font"] = self.font
        self.txtname.pack(side=LEFT)

        # Phone section:
        self.lbltelephone = Label(self.container4, text="Phone: ",
        font=self.font, width=10)
        self.lbltelephone.pack(side=LEFT)

        # Entry "Phone":
        self.txtphone = Entry(self.container4)
        self.txtphone["width"] = 25
        self.txtphone["font"] = self.font
        self.txtphone.pack(side=LEFT)

        # Email section: 
        self.lblemail= Label(self.container5, text="Email: ",
        font=self.font, width=10)
        self.lblemail.pack(side=LEFT)

        # Entry "Email":
        self.txtemail = Entry(self.container5)
        self.txtemail["width"] = 25
        self.txtemail["font"] = self.font
        self.txtemail.pack(side=LEFT)

        # User section:
        self.lbluser= Label(self.container6, text="Username: ",
        font=self.font, width=10)
        self.lbluser.pack(side=LEFT)

        # Entry "User":
        self.txtuser = Entry(self.container6)
        self.txtuser["width"] = 25
        self.txtuser["font"] = self.font
        self.txtuser.pack(side=LEFT)

        # Password section:
        self.lblpassword= Label(self.container7, text="Password: ",
        font=self.font, width=10)
        self.lblpassword.pack(side=LEFT)

        # Entry "Password":
        self.txtpassword = Entry(self.container7)
        self.txtpassword["width"] = 25
        self.txtpassword["show"] = "*"
        self.txtpassword["font"] = self.font
        self.txtpassword.pack(side=LEFT)

        # Insert User Button:
        self.bntInsert = Button(self.container8, text="Insert",
        font=self.font, width=12, bg="lightblue")
        self.bntInsert["command"] = self.insertUser
        self.bntInsert.pack (side=LEFT)

        # Change User Button:
        self.bntChange = Button(self.container8, text="Change",
        font=self.font, width=12, bg="lightblue")
        self.bntChange["command"] = self.changeUser
        self.bntChange.pack (side=LEFT)

        # Delete User Button:
        self.bntDelete = Button(self.container8, text="Delete",
        font=self.font, width=12, bg="lightblue")
        self.bntDelete["command"] = self.deleteUser
        self.bntDelete.pack(side=LEFT)

        # Enter App:
        self.bntEnter = Button(self.container10, text="Enter",
        font=self.font, width=12, bg="lightblue", command=Application)
        self.bntEnter["command"] = self.enterApplication
        self.bntEnter.pack()

        # Lblmsg Font & Text:
        self.lblmsg = Label(self.container9, text="")
        self.lblmsg["font"] = ("Arial", "10", "italic")
        self.lblmsg.pack()

    # Function to insert a new user:
    def insertUser(self): # Working

        user = Users()

        user.name = self.txtname.get()
        user.phone = self.txtphone.get()
        user.email = self.txtemail.get()
        user.user = self.txtuser.get()
        user.password = self.txtpassword.get()

        self.lblmsg["text"] = user.insertUser()

        self.txtiduser.delete(0, END)
        self.txtname.delete(0, END)
        self.txtphone.delete(0, END)
        self.txtemail.delete(0, END)
        self.txtuser.delete(0, END)
        self.txtpassword.delete(0, END)

    # Function to change the user:
    def changeUser(self): # Working

        user = Users()

        user.iduser = self.txtiduser.get()
        user.name = self.txtname.get()
        user.phone = self.txtphone.get()
        user.email = self.txtemail.get()
        user.user = self.txtuser.get()
        user.password = self.txtpassword.get()

        self.lblmsg["text"] = user.updateUser()

        self.txtiduser.delete(0, END)
        self.txtname.delete(0, END)
        self.txtphone.delete(0, END)
        self.txtemail.delete(0, END)
        self.txtuser.delete(0, END)
        self.txtpassword.delete(0, END)

    # Function to delete an existent user:
    def deleteUser(self): # Working

        user = Users()

        user.iduser = self.txtiduser.get()

        self.lblmsg["text"] = user.deleteUser()

        self.txtiduser.delete(0, END)
        self.txtname.delete(0, END)
        self.txtphone.delete(0, END)
        self.txtemail.delete(0, END)
        self.txtuser.delete(0, END)
        self.txtpassword.delete(0, END)

    # Function to search for an user:
    def searchUser(self): # Working
        
        user = Users()

        iduser = self.txtiduser.get()

        self.lblmsg["text"] = user.selectUser(iduser)

        self.txtiduser.delete(0, END)
        self.txtiduser.insert(INSERT, user.iduser)  # type: ignore

        self.txtname.delete(0, END)
        self.txtname.insert(INSERT, user.name)

        self.txtphone.delete(0, END)
        self.txtphone.insert(INSERT,user.phone)

        self.txtemail.delete(0, END)
        self.txtemail.insert(INSERT, user.email)

        self.txtuser.delete(0, END)
        self.txtuser.insert(INSERT, user.user)

        self.txtpassword.delete(0, END)
        self.txtpassword.insert(INSERT,user.password)

    # Function to enter login and open the app:
    def enterApplication(self):
        
        app = Application()
        user = Users()

        iduser = self.txtiduser.get()

        self.lblmsg["text"] = user.selectUser(iduser)

        self.txtiduser.delete(0, END)
        self.txtiduser.insert(INSERT, user.iduser)  # type: ignore

        self.txtuser.delete(0, END)
        self.txtuser.insert(INSERT, user.user)

        self.txtpassword.delete(0, END)
        self.txtpassword.insert(INSERT,user.password)

# Application code:
class Application: # Working

    def __init__(self, master=None):

        # Create a new window to the App
        self.top = Toplevel()
        self.top.title("Lyrics Idiomas - App")

        # Logo image of "App GUI"
        img = PhotoImage(file="C:/Users/Bryao/OneDrive/Área de Trabalho/BYU Lessons/BYU Idaho/CSE 111 - Programming With Functions/Prove Assignments/W11, W12 & W13/icon.png")
        self.top.tk.call("wm", "iconphoto", self.top._w, img)  # type: ignore

        # The margin is not resizable
        self.top.wm_resizable(width=False, height=False)

# Opening the window with title:
login = Tk()
login.title("Lyrics Idiomas - Login")

# The margin is not resizable
login.wm_resizable(width=False, height=False)

# Logo image of "Login GUI"
img = PhotoImage(file="C:/Users/Bryao/OneDrive/Área de Trabalho/BYU Lessons/BYU Idaho/CSE 111 - Programming With Functions/Prove Assignments/W11, W12 & W13/icon.png")
login.tk.call("wm", "iconphoto", login._w, img)  # type: ignore

# Login window initiated
Login(login)
login.mainloop()