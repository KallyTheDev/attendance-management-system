import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


class StudentsPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management")
        self.root.state("zoomed")
        self.root.configure(bg="#f4f6f8")

        self.selected_id = None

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

        # MAIN CONTAINER
        main_container = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )
        main_container.pack(
            fill="both",
            expand=True
        )

        # SIDEBAR
        sidebar = tk.Frame(
            main_container,
            bg="#1f4e78",
            width=230
        )
        sidebar.pack(
            side="left",
            fill="y"
        )
        sidebar.pack_propagate(False)

        title = tk.Label(
            sidebar,
            text="ATTENDANCE\nSYSTEM",
            font=("Arial", 20, "bold"),
            bg="#1f4e78",
            fg="white",
            justify="left"
        )
        title.pack(
            anchor="w",
            padx=28,
            pady=(35, 40)
        )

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
        dashboard_btn.pack(
            fill="x",
            ipady=14
        )

        students_btn = tk.Button(
            sidebar,
            text="Students",
            font=("Arial", 11, "bold"),
            bg="#163a5c",
            fg="white",
            bd=0,
            anchor="w",
            padx=25
        )
        students_btn.pack(
            fill="x",
            ipady=14
        )

        attendance_btn = tk.Button(
            sidebar,
            text="Attendance",
            font=("Arial", 11),
            bg="#1f4e78",
            fg="white",
            bd=0,
            anchor="w",
            padx=25,
            command=self.open_attendance
        )
        attendance_btn.pack(
            fill="x",
            ipady=14
        )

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
        records_btn.pack(
            fill="x",
            ipady=14
        )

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
        reports_btn.pack(
            fill="x",
            ipady=14
        )

        # RIGHT AREA
        right_area = tk.Frame(
            main_container,
            bg="#f4f6f8"
        )
        right_area.pack(
            side="right",
            fill="both",
            expand=True
        )

        # TOPBAR
        topbar = tk.Frame(
            right_area,
            bg="white",
            height=80
        )
        topbar.pack(fill="x")
        topbar.pack_propagate(False)

        heading = tk.Label(
            topbar,
            text="Student Management",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#222222"
        )
        heading.pack(
            side="left",
            padx=35
        )

        # MAIN CONTENT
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

        # FORM SECTION
        form_frame = tk.Frame(
            content,
            bg="white",
            width=350
        )
        form_frame.pack(
            side="left",
            fill="y",
            padx=(0, 20)
        )
        form_frame.pack_propagate(False)

        form_title = tk.Label(
            form_frame,
            text="Student Details",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#222222"
        )
        form_title.pack(
            anchor="w",
            padx=25,
            pady=(25, 20)
        )

        # NAME
        self.create_label(
            form_frame,
            "Student Name"
        )

        self.name_entry = self.create_entry(
            form_frame
        )

        # ROLL NUMBER
        self.create_label(
            form_frame,
            "Roll Number"
        )

        self.roll_entry = self.create_entry(
            form_frame
        )

        # DEPARTMENT
        self.create_label(
            form_frame,
            "Department"
        )

        self.department_entry = self.create_entry(
            form_frame
        )

        # EMAIL
        self.create_label(
            form_frame,
            "Email"
        )

        self.email_entry = self.create_entry(
            form_frame
        )

        # PHONE
        self.create_label(
            form_frame,
            "Phone Number"
        )

        self.phone_entry = self.create_entry(
            form_frame
        )

        # BUTTONS
        add_button = tk.Button(
            form_frame,
            text="ADD STUDENT",
            font=("Arial", 11, "bold"),
            bg="#1f4e78",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.add_student
        )
        add_button.pack(
            fill="x",
            padx=25,
            pady=(25, 8),
            ipady=10
        )

        update_button = tk.Button(
            form_frame,
            text="UPDATE",
            font=("Arial", 11, "bold"),
            bg="#28a745",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.update_student
        )
        update_button.pack(
            fill="x",
            padx=25,
            pady=8,
            ipady=10
        )

        clear_button = tk.Button(
            form_frame,
            text="CLEAR",
            font=("Arial", 11, "bold"),
            bg="#6c757d",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.clear_fields
        )
        clear_button.pack(
            fill="x",
            padx=25,
            pady=8,
            ipady=10
        )

        # TABLE SECTION
        table_frame = tk.Frame(
            content,
            bg="white"
        )
        table_frame.pack(
            side="right",
            fill="both",
            expand=True
        )

        table_title = tk.Label(
            table_frame,
            text="Student Records",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#222222"
        )
        table_title.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        # SEARCH BAR
        search_frame = tk.Frame(
            table_frame,
            bg="white"
        )
        search_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )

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

        search_button = tk.Button(
            search_frame,
            text="Search",
            font=("Arial", 10, "bold"),
            bg="#1f4e78",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.search_students
        )
        search_button.pack(
            side="left",
            padx=(10, 5),
            ipadx=18,
            ipady=8
        )

        refresh_button = tk.Button(
            search_frame,
            text="Refresh",
            font=("Arial", 10, "bold"),
            bg="#6c757d",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.load_students
        )
        refresh_button.pack(
            side="left",
            padx=5,
            ipadx=15,
            ipady=8
        )

        delete_button = tk.Button(
            search_frame,
            text="Delete",
            font=("Arial", 10, "bold"),
            bg="#dc3545",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.delete_student
        )
        delete_button.pack(
            side="left",
            padx=(5, 0),
            ipadx=18,
            ipady=8
        )

        # TREEVIEW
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
            "department",
            "email",
            "phone"
        )

        self.tree = ttk.Treeview(
            tree_container,
            columns=columns,
            show="headings"
        )

        self.tree.heading(
            "id",
            text="ID"
        )

        self.tree.heading(
            "name",
            text="Student Name"
        )

        self.tree.heading(
            "roll",
            text="Roll No."
        )

        self.tree.heading(
            "department",
            text="Department"
        )

        self.tree.heading(
            "email",
            text="Email"
        )

        self.tree.heading(
            "phone",
            text="Phone"
        )

        self.tree.column(
            "id",
            width=50,
            anchor="center"
        )

        self.tree.column(
            "name",
            width=180
        )

        self.tree.column(
            "roll",
            width=100
        )

        self.tree.column(
            "department",
            width=140
        )

        self.tree.column(
            "email",
            width=190
        )

        self.tree.column(
            "phone",
            width=120
        )

        scrollbar = ttk.Scrollbar(
            tree_container,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.tree.pack(
            fill="both",
            expand=True
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_student
        )

    def open_attendance(self):
        self.root.destroy()

        from attendance import start_attendance
        start_attendance()

    def create_label(self, parent, text):

        label = tk.Label(
            parent,
            text=text,
            font=("Arial", 10),
            bg="white",
            fg="#333333"
        )

        label.pack(
            anchor="w",
            padx=25,
            pady=(8, 5)
        )

    def create_entry(self, parent):

        entry = tk.Entry(
            parent,
            font=("Arial", 11),
            relief="solid",
            bd=1
        )

        entry.pack(
            fill="x",
            padx=25,
            ipady=7
        )

        return entry

    def add_student(self):

        name = self.name_entry.get().strip()
        roll = self.roll_entry.get().strip()
        department = self.department_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()

        if name == "" or roll == "":
            messagebox.showwarning(
                "Required",
                "Student name and roll number are required."
            )
            return

        connection = connect_db()

        if not connection:
            messagebox.showerror(
                "Database Error",
                "Unable to connect to database."
            )
            return

        try:

            cursor = connection.cursor()

            query = """
            INSERT INTO students
            (name, roll_no, department, email, phone)
            VALUES (%s, %s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (
                    name,
                    roll,
                    department,
                    email,
                    phone
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Student added successfully."
            )

            self.clear_fields()
            self.load_students()

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            if connection.is_connected():
                connection.close()

    def load_students(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        connection = connect_db()

        if not connection:
            return

        try:

            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT
                id,
                name,
                roll_no,
                department,
                email,
                phone
                FROM students
                ORDER BY id DESC
                """
            )

            rows = cursor.fetchall()

            for row in rows:
                self.tree.insert(
                    "",
                    "end",
                    values=row
                )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            if connection.is_connected():
                connection.close()

    def select_student(self, event):

        selected = self.tree.focus()

        if not selected:
            return

        data = self.tree.item(
            selected,
            "values"
        )

        if not data:
            return

        self.selected_id = data[0]

        self.clear_fields(
            reset_id=False
        )

        self.name_entry.insert(
            0,
            data[1]
        )

        self.roll_entry.insert(
            0,
            data[2]
        )

        self.department_entry.insert(
            0,
            data[3]
        )

        self.email_entry.insert(
            0,
            data[4]
        )

        self.phone_entry.insert(
            0,
            data[5]
        )

    def update_student(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Select Student",
                "Please select a student from the table first."
            )

            return

        name = self.name_entry.get().strip()
        roll = self.roll_entry.get().strip()
        department = self.department_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()

        connection = connect_db()

        if not connection:
            return

        try:

            cursor = connection.cursor()

            query = """
            UPDATE students
            SET
            name = %s,
            roll_no = %s,
            department = %s,
            email = %s,
            phone = %s
            WHERE id = %s
            """

            cursor.execute(
                query,
                (
                    name,
                    roll,
                    department,
                    email,
                    phone,
                    self.selected_id
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Updated",
                "Student record updated successfully."
            )

            self.clear_fields()
            self.load_students()

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            if connection.is_connected():
                connection.close()

    def delete_student(self):

        selected = self.tree.focus()

        if not selected:

            messagebox.showwarning(
                "Select Student",
                "Please select a student first."
            )

            return

        data = self.tree.item(
            selected,
            "values"
        )

        student_id = data[0]

        answer = messagebox.askyesno(
            "Delete Student",
            "Are you sure you want to delete this student?"
        )

        if not answer:
            return

        connection = connect_db()

        if not connection:
            return

        try:

            cursor = connection.cursor()

            cursor.execute(
                "DELETE FROM students WHERE id = %s",
                (student_id,)
            )

            connection.commit()

            messagebox.showinfo(
                "Deleted",
                "Student deleted successfully."
            )

            self.clear_fields()
            self.load_students()

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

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

            query = """
            SELECT
            id,
            name,
            roll_no,
            department,
            email,
            phone
            FROM students
            WHERE
            name LIKE %s
            OR roll_no LIKE %s
            OR department LIKE %s
            """

            search_value = "%" + search_text + "%"

            cursor.execute(
                query,
                (
                    search_value,
                    search_value,
                    search_value
                )
            )

            rows = cursor.fetchall()

            for row in rows:

                self.tree.insert(
                    "",
                    "end",
                    values=row
                )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            if connection.is_connected():
                connection.close()

    def clear_fields(
        self,
        reset_id=True
    ):

        self.name_entry.delete(
            0,
            tk.END
        )

        self.roll_entry.delete(
            0,
            tk.END
        )

        self.department_entry.delete(
            0,
            tk.END
        )

        self.email_entry.delete(
            0,
            tk.END
        )

        self.phone_entry.delete(
            0,
            tk.END
        )

        if reset_id:
            self.selected_id = None

    def back_dashboard(self):

        self.root.destroy()

        from dashboard import start_dashboard
        start_dashboard()


def start_students():

    root = tk.Tk()

    StudentsPage(root)

    root.mainloop()


if __name__ == "__main__":
    start_students()