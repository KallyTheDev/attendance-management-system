import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from database import connect_db


class AttendancePage:
    def __init__(self, root):
        self.root = root
        self.root.title("Attendance Management")
        self.root.state("zoomed")
        self.root.configure(bg="#f4f6f8")

        self.selected_student_id = None
        self.selected_student_name = None

        self.create_layout()
        self.load_students()

    def open_records(self):

        self.root.destroy()

        from records import start_records
        start_records()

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
            font=("Arial", 11, "bold"),
            bg="#163a5c",
            fg="white",
            bd=0,
            anchor="w",
            padx=25
        )
        attendance_btn.pack(fill="x", ipady=14)

        records_btn = tk.Button(
            sidebar,
            text="Attendance Records",
            cursor="hand2",
            command=self.open_records,
            font=("Arial", 11),
            bg="#1f4e78",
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
            text="Attendance Management",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#222222"
        )
        heading.pack(side="left", padx=35)

        date_label = tk.Label(
            topbar,
            text=f"Date: {date.today().strftime('%d-%m-%Y')}",
            font=("Arial", 11),
            bg="white",
            fg="#666666"
        )
        date_label.pack(side="right", padx=35)

        content = tk.Frame(
            right_area,
            bg="#f4f6f8"
        )
        content.pack(fill="both", expand=True, padx=30, pady=25)

        # LEFT CONTROL PANEL
        control_frame = tk.Frame(
            content,
            bg="white",
            width=320
        )
        control_frame.pack(side="left", fill="y", padx=(0, 20))
        control_frame.pack_propagate(False)

        control_title = tk.Label(
            control_frame,
            text="Mark Attendance",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#222222"
        )
        control_title.pack(anchor="w", padx=25, pady=(25, 20))

        selected_label = tk.Label(
            control_frame,
            text="Selected Student",
            font=("Arial", 10),
            bg="white",
            fg="#333333"
        )
        selected_label.pack(anchor="w", padx=25, pady=(10, 5))

        self.student_name_label = tk.Label(
            control_frame,
            text="No student selected",
            font=("Arial", 12, "bold"),
            bg="#f2f2f2",
            fg="#555555",
            anchor="w",
            padx=10
        )
        self.student_name_label.pack(
            fill="x",
            padx=25,
            ipady=10
        )

        present_btn = tk.Button(
            control_frame,
            text="MARK PRESENT",
            font=("Arial", 11, "bold"),
            bg="#28a745",
            fg="white",
            bd=0,
            cursor="hand2",
            command=lambda: self.mark_single("Present")
        )
        present_btn.pack(fill="x", padx=25, pady=(30, 10), ipady=12)

        absent_btn = tk.Button(
            control_frame,
            text="MARK ABSENT",
            font=("Arial", 11, "bold"),
            bg="#dc3545",
            fg="white",
            bd=0,
            cursor="hand2",
            command=lambda: self.mark_single("Absent")
        )
        absent_btn.pack(fill="x", padx=25, pady=10, ipady=12)

        separator = tk.Frame(
            control_frame,
            bg="#dddddd",
            height=1
        )
        separator.pack(fill="x", padx=25, pady=25)

        bulk_title = tk.Label(
            control_frame,
            text="Bulk Attendance",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#222222"
        )
        bulk_title.pack(anchor="w", padx=25)

        all_present_btn = tk.Button(
            control_frame,
            text="MARK ALL PRESENT",
            font=("Arial", 10, "bold"),
            bg="#1f4e78",
            fg="white",
            bd=0,
            cursor="hand2",
            command=lambda: self.mark_all("Present")
        )
        all_present_btn.pack(fill="x", padx=25, pady=(20, 10), ipady=10)

        all_absent_btn = tk.Button(
            control_frame,
            text="MARK ALL ABSENT",
            font=("Arial", 10, "bold"),
            bg="#6c757d",
            fg="white",
            bd=0,
            cursor="hand2",
            command=lambda: self.mark_all("Absent")
        )
        all_absent_btn.pack(fill="x", padx=25, pady=10, ipady=10)

        # TABLE AREA
        table_frame = tk.Frame(
            content,
            bg="white"
        )
        table_frame.pack(side="right", fill="both", expand=True)

        table_title = tk.Label(
            table_frame,
            text="Students",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#222222"
        )
        table_title.pack(anchor="w", padx=20, pady=(20, 10))

        search_frame = tk.Frame(
            table_frame,
            bg="white"
        )
        search_frame.pack(fill="x", padx=20, pady=(0, 15))

        self.search_entry = tk.Entry(
            search_frame,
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

        search_btn = tk.Button(
            search_frame,
            text="Search",
            font=("Arial", 10, "bold"),
            bg="#1f4e78",
            fg="white",
            bd=0,
            command=self.search_students
        )
        search_btn.pack(
            side="left",
            padx=(10, 5),
            ipadx=18,
            ipady=8
        )

        refresh_btn = tk.Button(
            search_frame,
            text="Refresh",
            font=("Arial", 10, "bold"),
            bg="#6c757d",
            fg="white",
            bd=0,
            command=self.load_students
        )
        refresh_btn.pack(
            side="left",
            padx=5,
            ipadx=15,
            ipady=8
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
            "name",
            "roll",
            "department"
        )

        self.tree = ttk.Treeview(
            tree_container,
            columns=columns,
            show="headings"
        )

        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Student Name")
        self.tree.heading("roll", text="Roll Number")
        self.tree.heading("department", text="Department")

        self.tree.column("id", width=70, anchor="center")
        self.tree.column("name", width=240)
        self.tree.column("roll", width=140)
        self.tree.column("department", width=180)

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

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_student
        )

    def load_students(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        connection = connect_db()

        if not connection:
            return

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT id, name, roll_no, department
                FROM students
                ORDER BY name ASC
            """)

            rows = cursor.fetchall()

            for row in rows:
                self.tree.insert("", "end", values=row)

        except Exception as error:
            messagebox.showerror("Error", str(error))

        finally:
            if connection.is_connected():
                connection.close()

    def search_students(self):

        search_text = self.search_entry.get().strip()

        for row in self.tree.get_children():
            self.tree.delete(row)

        connection = connect_db()

        if not connection:
            return

        try:
            cursor = connection.cursor()

            value = "%" + search_text + "%"

            cursor.execute("""
                SELECT id, name, roll_no, department
                FROM students
                WHERE name LIKE %s
                OR roll_no LIKE %s
                OR department LIKE %s
                ORDER BY name ASC
            """, (value, value, value))

            rows = cursor.fetchall()

            for row in rows:
                self.tree.insert("", "end", values=row)

        except Exception as error:
            messagebox.showerror("Error", str(error))

        finally:
            if connection.is_connected():
                connection.close()

    def select_student(self, event):

        selected = self.tree.focus()

        if not selected:
            return

        data = self.tree.item(selected, "values")

        if not data:
            return

        self.selected_student_id = data[0]
        self.selected_student_name = data[1]

        self.student_name_label.config(
            text=f"{data[1]}  |  {data[2]}"
        )

    def mark_single(self, status):

        if self.selected_student_id is None:
            messagebox.showwarning(
                "Select Student",
                "Please select a student first."
            )
            return

        today = date.today()

        connection = connect_db()

        if not connection:
            return

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT id
                FROM attendance
                WHERE student_id = %s
                AND date = %s
            """, (
                self.selected_student_id,
                today
            ))

            existing = cursor.fetchone()

            if existing:
                messagebox.showwarning(
                    "Already Marked",
                    "Attendance for this student has already been marked today."
                )
                return

            cursor.execute("""
                INSERT INTO attendance
                (student_id, student_name, date, status)
                VALUES (%s, %s, %s, %s)
            """, (
                self.selected_student_id,
                self.selected_student_name,
                today,
                status
            ))

            connection.commit()

            messagebox.showinfo(
                "Success",
                f"{self.selected_student_name} marked {status}."
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:
            if connection.is_connected():
                connection.close()

    def mark_all(self, status):

        answer = messagebox.askyesno(
            "Confirm",
            f"Mark all students as {status} for today?"
        )

        if not answer:
            return

        today = date.today()

        connection = connect_db()

        if not connection:
            return

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT id, name
                FROM students
            """)

            students = cursor.fetchall()

            added = 0

            for student in students:

                student_id = student[0]
                student_name = student[1]

                cursor.execute("""
                    SELECT id
                    FROM attendance
                    WHERE student_id = %s
                    AND date = %s
                """, (
                    student_id,
                    today
                ))

                existing = cursor.fetchone()

                if not existing:

                    cursor.execute("""
                        INSERT INTO attendance
                        (student_id, student_name, date, status)
                        VALUES (%s, %s, %s, %s)
                    """, (
                        student_id,
                        student_name,
                        today,
                        status
                    ))

                    added += 1

            connection.commit()

            messagebox.showinfo(
                "Success",
                f"{added} student attendance records added."
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                str(error)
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


def start_attendance():

    root = tk.Tk()

    AttendancePage(root)

    root.mainloop()


if __name__ == "__main__":
    start_attendance()