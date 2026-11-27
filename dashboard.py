import tkinter as tk
from tkinter import messagebox
from database import connect_db


class Dashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Attendance Management System")
        self.root.state("zoomed")
        self.root.configure(bg="#f4f6f8")

        self.create_layout()

    def create_layout(self):

        # MAIN CONTAINER
        main_container = tk.Frame(self.root, bg="#f4f6f8")
        main_container.pack(fill="both", expand=True)

        # SIDEBAR
        self.sidebar = tk.Frame(
            main_container,
            bg="#1f4e78",
            width=230
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # RIGHT SIDE
        self.right_area = tk.Frame(
            main_container,
            bg="#f4f6f8"
        )
        self.right_area.pack(side="right", fill="both", expand=True)

        self.create_sidebar()
        self.create_topbar()
        self.create_dashboard_content()

    def create_sidebar(self):

        title = tk.Label(
            self.sidebar,
            text="ATTENDANCE\nSYSTEM",
            font=("Arial", 20, "bold"),
            bg="#1f4e78",
            fg="white",
            justify="left"
        )
        title.pack(anchor="w", padx=28, pady=(35, 40))

        dashboard_btn = tk.Button(
            self.sidebar,
            text="Dashboard",
            font=("Arial", 11, "bold"),
            bg="#163a5c",
            fg="white",
            bd=0,
            anchor="w",
            padx=25,
            cursor="hand2"
        )
        dashboard_btn.pack(fill="x", ipady=14)

        students_btn = tk.Button(
            self.sidebar,
            text="Students",
            font=("Arial", 11),
            bg="#1f4e78",
            fg="white",
            bd=0,
            anchor="w",
            padx=25,
            cursor="hand2",
            command=self.open_students
        )
        students_btn.pack(fill="x", ipady=14)

        attendance_btn = tk.Button(
            self.sidebar,
            text="Attendance",
            font=("Arial", 11),
            bg="#1f4e78",
            fg="white",
            bd=0,
            anchor="w",
            padx=25,
            cursor="hand2",
            command=self.open_attendance
        )
        attendance_btn.pack(fill="x", ipady=14)

        records_btn = tk.Button(
            self.sidebar,
            text="Attendance Records",
            font=("Arial", 11),
            bg="#1f4e78",
            fg="white",
            bd=0,
            anchor="w",
            padx=25,
            cursor="hand2",
            command=self.open_records
        )
        records_btn.pack(fill="x", ipady=14)

        reports_btn = tk.Button(
            self.sidebar,
            text="Reports",
            font=("Arial", 11),
            bg="#1f4e78",
            fg="white",
            bd=0,
            anchor="w",
            padx=25,
            cursor="hand2",
            command=self.open_reports
        )
        reports_btn.pack(fill="x", ipady=14)

        logout_frame = tk.Frame(
            self.sidebar,
            bg="#1f4e78"
        )
        logout_frame.pack(side="bottom", fill="x", padx=25, pady=30)

        logout_btn = tk.Button(
            logout_frame,
            text="Logout",
            font=("Arial", 11, "bold"),
            bg="#d9534f",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.logout
        )
        logout_btn.pack(fill="x", ipady=10)

    def create_topbar(self):

        topbar = tk.Frame(
            self.right_area,
            bg="white",
            height=80
        )
        topbar.pack(fill="x")
        topbar.pack_propagate(False)

        heading = tk.Label(
            topbar,
            text="Dashboard",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#222222"
        )
        heading.pack(side="left", padx=35)

        admin_label = tk.Label(
            topbar,
            text="Welcome, Admin",
            font=("Arial", 11),
            bg="white",
            fg="#666666"
        )
        admin_label.pack(side="right", padx=35)

    def create_dashboard_content(self):

        content = tk.Frame(
            self.right_area,
            bg="#f4f6f8"
        )
        content.pack(fill="both", expand=True, padx=35, pady=30)

        overview = tk.Label(
            content,
            text="Overview",
            font=("Arial", 18, "bold"),
            bg="#f4f6f8",
            fg="#333333"
        )
        overview.pack(anchor="w")

        cards_frame = tk.Frame(
            content,
            bg="#f4f6f8"
        )
        cards_frame.pack(fill="x", pady=(25, 40))

        for i in range(4):
            cards_frame.grid_columnconfigure(i, weight=1)

        student_count = self.get_student_count()
        present_count = self.get_attendance_count("Present")
        absent_count = self.get_attendance_count("Absent")
        total_records = self.get_total_attendance()

        self.create_card(
            cards_frame,
            0,
            "Total Students",
            student_count,
            "#2d89ef"
        )

        self.create_card(
            cards_frame,
            1,
            "Present",
            present_count,
            "#28a745"
        )

        self.create_card(
            cards_frame,
            2,
            "Absent",
            absent_count,
            "#dc3545"
        )

        self.create_card(
            cards_frame,
            3,
            "Attendance Records",
            total_records,
            "#6f42c1"
        )

        quick_title = tk.Label(
            content,
            text="Quick Actions",
            font=("Arial", 18, "bold"),
            bg="#f4f6f8",
            fg="#333333"
        )
        quick_title.pack(anchor="w")

        actions_frame = tk.Frame(
            content,
            bg="#f4f6f8"
        )
        actions_frame.pack(fill="x", pady=(20, 0))

        for i in range(4):
            actions_frame.grid_columnconfigure(i, weight=1)

        self.create_action_button(
            actions_frame,
            0,
            "Manage Students",
            self.open_students
        )

        self.create_action_button(
            actions_frame,
            1,
            "Mark Attendance",
            self.open_attendance
        )

        self.create_action_button(
            actions_frame,
            2,
            "View Records",
            self.open_records
        )

        self.create_action_button(
            actions_frame,
            3,
            "Reports",
            self.open_reports
        )

    def create_card(self, parent, column, title, value, color):

        card = tk.Frame(
            parent,
            bg="white",
            height=130,
            highlightbackground="#dddddd",
            highlightthickness=1
        )

        card.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=10
        )

        card.grid_propagate(False)

        color_bar = tk.Frame(
            card,
            bg=color,
            width=8
        )
        color_bar.pack(side="left", fill="y")

        text_frame = tk.Frame(
            card,
            bg="white"
        )
        text_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=20
        )

        value_label = tk.Label(
            text_frame,
            text=str(value),
            font=("Arial", 26, "bold"),
            bg="white",
            fg="#222222"
        )
        value_label.pack(anchor="w", pady=(25, 5))

        title_label = tk.Label(
            text_frame,
            text=title,
            font=("Arial", 11),
            bg="white",
            fg="#666666"
        )
        title_label.pack(anchor="w")

    def create_action_button(self, parent, column, text, command):

        button = tk.Button(
            parent,
            text=text,
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#1f4e78",
            bd=1,
            relief="solid",
            cursor="hand2",
            command=command
        )

        button.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=10,
            ipady=22
        )

    def get_student_count(self):

        connection = connect_db()

        if not connection:
            return 0

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM students")
            result = cursor.fetchone()
            return result[0]

        except:
            return 0

        finally:
            if connection.is_connected():
                connection.close()

    def get_attendance_count(self, status):

        connection = connect_db()

        if not connection:
            return 0

        try:
            cursor = connection.cursor()

            query = """
            SELECT COUNT(*)
            FROM attendance
            WHERE status = %s
            """

            cursor.execute(query, (status,))
            result = cursor.fetchone()

            return result[0]

        except:
            return 0

        finally:
            if connection.is_connected():
                connection.close()

    def get_total_attendance(self):

        connection = connect_db()

        if not connection:
            return 0

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM attendance")
            result = cursor.fetchone()

            return result[0]

        except:
            return 0

        finally:
            if connection.is_connected():
                connection.close()

    def open_students(self):

        self.root.destroy()

        from students import start_students
        start_students()

    def open_attendance(self):

        self.root.destroy()

        from attendance import start_attendance
        start_attendance()

    def open_records(self):

        self.root.destroy()

        from records import start_records
        start_records()

    def open_reports(self):

        self.root.destroy()

        from reports import start_reports
        start_reports()

    def logout(self):

        answer = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if answer:
            self.root.destroy()

            from login import start_login
            start_login()


def start_dashboard():

    root = tk.Tk()

    Dashboard(root)

    root.mainloop()


if __name__ == "__main__":
    start_dashboard()