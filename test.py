import sqlite3
from tkinter import * # type: ignore

class Login:
    def __init__(self, login):
        self.newWindow = None

        mainframe = Frame(login)
        button = Button(mainframe, text="Open Window", command=self.open)
        button.pack(padx= 50, pady= 50)
        mainframe.pack()

    def open(self):
        self.newWindow = Application()

    def close(self):
        if self.newWindow != None:
            self.newWindow.top.destroy()

class Application(Toplevel):
    def __init__(self) -> None:
        self.top = Toplevel()
        label = Label(self.top, text="This is our new window")
        label.pack(padx= 50, pady= 50)
        button = Button(self.top, text="Close Window", command=self.top.destroy)
        button.pack(padx= 10, pady= 10)

# Opening the login window with title:
login = Tk()
root = Login(login)
login.title("Lyrics Idiomas")

# Logo image of "Login GUI"
img = PhotoImage(file="C:/Users/Bryao/OneDrive/Área de Trabalho/BYU Lessons/BYU Idaho/CSE 111 - Programming With Functions/Prove Assignments/W11, W12 & W13/icon.png")
login.tk.call("wm", "iconphoto", login._w, img)  # type: ignore

# Login window initiated
login.mainloop()