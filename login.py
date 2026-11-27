import tkinter as tk
from tkinter import messagebox
from database import connect_db


class LoginPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Attendance Management System")
        self.root.geometry("1000x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#ffffff")

        self.create_interface()

    def create_interface(self):

        # LEFT SIDE
        left_frame = tk.Frame(
            self.root,
            bg="#1f4e78",
            width=500,
            height=600
        )
        left_frame.place(x=0, y=0)

        title = tk.Label(
            left_frame,
            text="ATTENDANCE\nMANAGEMENT\nSYSTEM",
            font=("Arial", 28, "bold"),
            bg="#1f4e78",
            fg="white",
            justify="left"
        )
        title.place(x=70, y=180)

        subtitle = tk.Label(
            left_frame,
            text="Manage students and attendance easily",
            font=("Arial", 11),
            bg="#1f4e78",
            fg="#d9e6f2"
        )
        subtitle.place(x=72, y=325)

        # RIGHT SIDE
        right_frame = tk.Frame(
            self.root,
            bg="white",
            width=500,
            height=600
        )
        right_frame.place(x=500, y=0)

        login_title = tk.Label(
            right_frame,
            text="Admin Login",
            font=("Arial", 25, "bold"),
            bg="white",
            fg="#222222"
        )
        login_title.place(x=145, y=120)

        login_text = tk.Label(
            right_frame,
            text="Please enter your login details",
            font=("Arial", 10),
            bg="white",
            fg="gray"
        )
        login_text.place(x=150, y=165)

        # USERNAME
        username_label = tk.Label(
            right_frame,
            text="Username",
            font=("Arial", 11),
            bg="white",
            fg="#333333"
        )
        username_label.place(x=90, y=220)

        self.username_entry = tk.Entry(
            right_frame,
            font=("Arial", 12),
            width=31,
            bd=1,
            relief="solid"
        )
        self.username_entry.place(
            x=90,
            y=250,
            height=40
        )

        # PASSWORD
        password_label = tk.Label(
            right_frame,
            text="Password",
            font=("Arial", 11),
            bg="white",
            fg="#333333"
        )
        password_label.place(x=90, y=315)

        self.password_entry = tk.Entry(
            right_frame,
            font=("Arial", 12),
            width=31,
            bd=1,
            relief="solid",
            show="*"
        )
        self.password_entry.place(
            x=90,
            y=345,
            height=40
        )

        # SHOW PASSWORD
        self.show_password_var = tk.BooleanVar()

        show_password = tk.Checkbutton(
            right_frame,
            text="Show Password",
            variable=self.show_password_var,
            command=self.toggle_password,
            bg="white",
            activebackground="white",
            font=("Arial", 9)
        )
        show_password.place(x=86, y=395)

        # LOGIN BUTTON
        login_button = tk.Button(
            right_frame,
            text="LOGIN",
            font=("Arial", 12, "bold"),
            bg="#1f4e78",
            fg="white",
            activebackground="#163a5c",
            activeforeground="white",
            cursor="hand2",
            bd=0,
            command=self.login
        )
        login_button.place(
            x=90,
            y=445,
            width=315,
            height=45
        )

        # Enter key login
        self.root.bind("<Return>", lambda event: self.login())

    def toggle_password(self):

        if self.show_password_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

    def login(self):

        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if username == "" or password == "":
            messagebox.showwarning(
                "Warning",
                "Please enter username and password."
            )
            return

        connection = connect_db()

        if connection is None:
            messagebox.showerror(
                "Database Error",
                "Unable to connect to database."
            )
            return

        try:
            cursor = connection.cursor()

            query = """
            SELECT * FROM admins
            WHERE username = %s
            AND password = %s
            """

            cursor.execute(
                query,
                (username, password)
            )

            admin = cursor.fetchone()

            if admin:

                messagebox.showinfo(
                    "Login Successful",
                    "Welcome Admin"
                )

                self.open_dashboard()

            else:

                messagebox.showerror(
                    "Login Failed",
                    "Invalid username or password."
                )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            if connection.is_connected():
                connection.close()

    def open_dashboard(self):

        self.root.destroy()

        from dashboard import start_dashboard
        start_dashboard()

            # We will connect dashboard.py here next


def start_login():

    root = tk.Tk()

    LoginPage(root)

    root.mainloop()


if __name__ == "__main__":
    start_login()