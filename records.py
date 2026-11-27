import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


class RecordsPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Attendance Records")
        self.root.state("zoomed")
        self.root.configure(bg="#f4f6f8")

        self.create_layout()
        self.load_records()

    def open_reports(self):

        self.root.destroy()

        from reports import start_reports
        start_reports()

    def create_layout(self):

        main_container = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )
        main_container.pack(fill="both", expand=True)

        # SIDEBAR
        sidebar = tk.Frame(
            main_container,
            bg="#1f4e78",
            width=230
        )
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        title = tk.Label(
            sidebar,
            text="ATTENDANCE\nSYSTEM",
            font=("Arial", 20, "bold"),
            bg="#1f4e78",
            fg="white",
            justify="left"
        )
        title.pack(anchor="w", padx=28, pady=(35, 40))

        dashboard_btn = tk.Button(
            sidebar,
            text="Dashboard",
            font=("Arial", 11),
            bg="#1f4e78",
            fg="white",
            bd=0,
            anchor="w",
            padx=25,
            cursor="hand2",
            command=self.back_dashboard
        )
        dashboard_btn.pack(fill="x", ipady=14)

        students_btn = tk.Button(
            sidebar,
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
            sidebar,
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
            sidebar,
            text="Attendance Records",
            font=("Arial", 11, "bold"),
            bg="#163a5c",
            fg="white",
            bd=0,
            anchor="w",
            padx=25
        )
        records_btn.pack(fill="x", ipady=14)

        reports_btn = tk.Button(
            sidebar,
            text="Reports",
            cursor="hand2",
            command=self.open_reports,
            font=("Arial", 11),
            bg="#1f4e78",
            fg="white",
            bd=0,
            anchor="w",
            padx=25
        )
        reports_btn.pack(fill="x", ipady=14)

        # RIGHT AREA
        right_area = tk.Frame(
            main_container,
            bg="#f4f6f8"
        )
        right_area.pack(side="right", fill="both", expand=True)

        topbar = tk.Frame(
            right_area,
            bg="white",
            height=80
        )
        topbar.pack(fill="x")
        topbar.pack_propagate(False)

        heading = tk.Label(
            topbar,
            text="Attendance Records",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#222222"
        )
        heading.pack(side="left", padx=35)

        content = tk.Frame(
            right_area,
            bg="#f4f6f8"
        )
        content.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        # FILTER AREA
        filter_frame = tk.Frame(
            content,
            bg="white"
        )
        filter_frame.pack(
            fill="x",
            pady=(0, 20)
        )

        filter_title = tk.Label(
            filter_frame,
            text="Search and Filter",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#222222"
        )
        filter_title.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        controls = tk.Frame(
            filter_frame,
            bg="white"
        )
        controls.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

        self.search_entry = tk.Entry(
            controls,
            font=("Arial", 11),
            relief="solid",
            bd=1
        )
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=8
        )

        self.date_entry = tk.Entry(
            controls,
            font=("Arial", 11),
            relief="solid",
            bd=1,
            width=18
        )
        self.date_entry.pack(
            side="left",
            padx=10,
            ipady=8
        )

        search_btn = tk.Button(
            controls,
            text="Search",
            font=("Arial", 10, "bold"),
            bg="#1f4e78",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.filter_records
        )
        search_btn.pack(
            side="left",
            padx=5,
            ipadx=18,
            ipady=8
        )

        refresh_btn = tk.Button(
            controls,
            text="Refresh",
            font=("Arial", 10, "bold"),
            bg="#6c757d",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.load_records
        )
        refresh_btn.pack(
            side="left",
            padx=5,
            ipadx=18,
            ipady=8
        )

        # TABLE
        table_frame = tk.Frame(
            content,
            bg="white"
        )
        table_frame.pack(
            fill="both",
            expand=True
        )

        table_title = tk.Label(
            table_frame,
            text="Attendance List",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#222222"
        )
        table_title.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        tree_container = tk.Frame(
            table_frame,
            bg="white"
        )
        tree_container.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        columns = (
            "id",
            "student_id",
            "student_name",
            "date",
            "status"
        )

        self.tree = ttk.Treeview(
            tree_container,
            columns=columns,
            show="headings"
        )

        self.tree.heading("id", text="ID")
        self.tree.heading("student_id", text="Student ID")
        self.tree.heading("student_name", text="Student Name")
        self.tree.heading("date", text="Date")
        self.tree.heading("status", text="Status")

        self.tree.column("id", width=70, anchor="center")
        self.tree.column("student_id", width=100, anchor="center")
        self.tree.column("student_name", width=250)
        self.tree.column("date", width=150, anchor="center")
        self.tree.column("status", width=140, anchor="center")

        scrollbar = ttk.Scrollbar(
            tree_container,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)

    def load_records(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        connection = connect_db()

        if not connection:
            return

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                id,
                student_id,
                student_name,
                date,
                status
                FROM attendance
                ORDER BY date DESC, id DESC
            """)

            rows = cursor.fetchall()

            for row in rows:
                self.tree.insert("", "end", values=row)

        except Exception as error:
            messagebox.showerror("Error", str(error))

        finally:
            if connection.is_connected():
                connection.close()

    def filter_records(self):

        search_text = self.search_entry.get().strip()
        date_text = self.date_entry.get().strip()

        for row in self.tree.get_children():
            self.tree.delete(row)

        connection = connect_db()

        if not connection:
            return

        try:
            cursor = connection.cursor()

            query = """
                SELECT
                id,
                student_id,
                student_name,
                date,
                status
                FROM attendance
                WHERE 1=1
            """

            values = []

            if search_text:
                query += " AND student_name LIKE %s"
                values.append("%" + search_text + "%")

            if date_text:
                query += " AND date = %s"
                values.append(date_text)

            query += " ORDER BY date DESC, id DESC"

            cursor.execute(query, tuple(values))

            rows = cursor.fetchall()

            for row in rows:
                self.tree.insert("", "end", values=row)

        except Exception as error:
            messagebox.showerror(
                "Error",
                "Use date format YYYY-MM-DD.\n\n" + str(error)
            )

        finally:
            if connection.is_connected():
                connection.close()

    def back_dashboard(self):

        self.root.destroy()

        from dashboard import start_dashboard
        start_dashboard()

    def open_students(self):

        self.root.destroy()

        from students import start_students
        start_students()

    def open_attendance(self):

        self.root.destroy()

        from attendance import start_attendance
        start_attendance()


def start_records():

    root = tk.Tk()

    RecordsPage(root)

    root.mainloop()


if __name__ == "__main__":
    start_records()