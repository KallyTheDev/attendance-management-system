import tkinter as tk
from tkinter import messagebox, filedialog
from database import connect_db
from openpyxl import Workbook


class ReportsPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Reports")
        self.root.state("zoomed")
        self.root.configure(bg="#f4f6f8")

        self.create_layout()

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
            sidebar,
            text="Reports",
            font=("Arial", 11, "bold"),
            bg="#163a5c",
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
            text="Reports",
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
            padx=35,
            pady=30
        )

        overview = tk.Label(
            content,
            text="Attendance Summary",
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

        student_count = self.get_count("students")
        total_attendance = self.get_count("attendance")
        present_count = self.get_status_count("Present")
        absent_count = self.get_status_count("Absent")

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
            "Total Records",
            total_attendance,
            "#6f42c1"
        )

        self.create_card(
            cards_frame,
            2,
            "Present",
            present_count,
            "#28a745"
        )

        self.create_card(
            cards_frame,
            3,
            "Absent",
            absent_count,
            "#dc3545"
        )

        export_frame = tk.Frame(
            content,
            bg="white"
        )
        export_frame.pack(fill="x", pady=(10, 0))

        export_title = tk.Label(
            export_frame,
            text="Export Attendance",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#222222"
        )
        export_title.pack(
            anchor="w",
            padx=25,
            pady=(25, 10)
        )

        export_text = tk.Label(
            export_frame,
            text="Export all attendance records to an Excel file.",
            font=("Arial", 11),
            bg="white",
            fg="#666666"
        )
        export_text.pack(
            anchor="w",
            padx=25
        )

        export_button = tk.Button(
            export_frame,
            text="EXPORT TO EXCEL",
            font=("Arial", 11, "bold"),
            bg="#1f4e78",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.export_excel
        )
        export_button.pack(
            anchor="w",
            padx=25,
            pady=25,
            ipadx=25,
            ipady=10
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
        value_label.pack(
            anchor="w",
            pady=(25, 5)
        )

        title_label = tk.Label(
            text_frame,
            text=title,
            font=("Arial", 11),
            bg="white",
            fg="#666666"
        )
        title_label.pack(anchor="w")

    def get_count(self, table_name):

        connection = connect_db()

        if not connection:
            return 0

        try:
            cursor = connection.cursor()

            cursor.execute(
                f"SELECT COUNT(*) FROM {table_name}"
            )

            result = cursor.fetchone()

            return result[0]

        except:
            return 0

        finally:
            if connection.is_connected():
                connection.close()

    def get_status_count(self, status):

        connection = connect_db()

        if not connection:
            return 0

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT COUNT(*)
                FROM attendance
                WHERE status = %s
                """,
                (status,)
            )

            result = cursor.fetchone()

            return result[0]

        except:
            return 0

        finally:
            if connection.is_connected():
                connection.close()

    def export_excel(self):

        connection = connect_db()

        if not connection:
            messagebox.showerror(
                "Database Error",
                "Unable to connect to database."
            )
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
                ORDER BY date DESC
            """)

            records = cursor.fetchall()

            if not records:
                messagebox.showwarning(
                    "No Records",
                    "There are no attendance records to export."
                )
                return

            file_path = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[
                    ("Excel Workbook", "*.xlsx")
                ],
                initialfile="attendance_report.xlsx"
            )

            if not file_path:
                return

            workbook = Workbook()

            sheet = workbook.active
            sheet.title = "Attendance Report"

            headings = [
                "ID",
                "Student ID",
                "Student Name",
                "Date",
                "Status"
            ]

            sheet.append(headings)

            for record in records:
                sheet.append(record)

            workbook.save(file_path)

            messagebox.showinfo(
                "Export Successful",
                "Attendance report exported successfully."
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

    def open_attendance(self):

        self.root.destroy()

        from attendance import start_attendance
        start_attendance()

    def open_records(self):

        self.root.destroy()

        from records import start_records
        start_records()


def start_reports():

    root = tk.Tk()

    ReportsPage(root)

    root.mainloop()


if __name__ == "__main__":
    start_reports()