
import tkinter as tk
from tkinter import ttk, messagebox
import pymysql
from datetime import datetime

# pymysql, mysql.connector, sqlite3

win = tk.Tk()
win.geometry("1350x700+0+0")
win.title("Student Registration System")

# win.configure(background="blue")

title_label = tk.Label(
    win,
    text="Student Registration System",
    font=("Arial", 30, "bold"),
    border=12,
    relief=tk.GROOVE,
    bg='lightgrey',
    foreground='black',
)
title_label.pack(side=tk.TOP, fill=tk.X)

detail_frame = tk.LabelFrame(
    win,
    text="Enter Details",
    font=("Arial", 20, "bold"),
    bg="lightgrey",
    fg="black",
    bd=12,
    relief=tk.GROOVE
)
detail_frame.place(x=20, y=90, width=445, height=580)

data_frame = tk.Frame(
    win,
    bd=12,
    bg="lightgrey",
    relief=tk.GROOVE
)
data_frame.place(x=475, y=90, width=810, height=575)

# ========== Variables ==========

rollno = tk.StringVar()
name = tk.StringVar()
class_var = tk.StringVar()
section_var = tk.StringVar()
contact_var = tk.StringVar()
fathers_var = tk.StringVar()
address_var = tk.StringVar()
gender_var = tk.StringVar()
dob = tk.StringVar()

search_by = tk.StringVar()

# Keeps track of the original roll number
# when selecting a student for updating or deleting.
selected_rollno = None

# =============================

# ========= ENTRY =========

rollno_Ibl = tk.Label(
    detail_frame,
    text="Roll no",
    font=("Arial", 15, "bold"),
    bg="lightgrey",
    fg="black"
)
rollno_Ibl.grid(row=0, column=0, padx=2, pady=2)

rollno_ent = tk.Entry(
    detail_frame,
    bd=7,
    font=('Arial', 15),
    textvariable=rollno
)
rollno_ent.grid(row=0, column=1, padx=2, pady=2)

name_Ibl = tk.Label(
    detail_frame,
    text="Name",
    font=("Arial", 15, "bold"),
    bg="lightgrey",
    fg="black"
)
name_Ibl.grid(row=1, column=0, padx=2, pady=2)

name_ent = tk.Entry(
    detail_frame,
    bd=7,
    font=('Arial', 15),
    textvariable=name
)
name_ent.grid(row=1, column=1, padx=2, pady=2)

class_Ibl = tk.Label(
    detail_frame,
    text="Class",
    font=("Arial", 15, "bold"),
    bg="lightgrey",
    fg="black"
)
class_Ibl.grid(row=2, column=0, padx=2, pady=2)

class_ent = tk.Entry(
    detail_frame,
    bd=7,
    font=('Arial', 15),
    textvariable=class_var
)
class_ent.grid(row=2, column=1, padx=2, pady=2)

section_Ibl = tk.Label(
    detail_frame,
    text="Section",
    font=("Arial", 15, "bold"),
    bg="lightgrey",
    fg="black"
)
section_Ibl.grid(row=3, column=0, padx=2, pady=2)

section_ent = tk.Entry(
    detail_frame,
    bd=7,
    font=('Arial', 15),
    textvariable=section_var
)
section_ent.grid(row=3, column=1, padx=2, pady=2)

contact_Ibl = tk.Label(
    detail_frame,
    text="Contact",
    font=("Arial", 15, "bold"),
    bg="lightgrey",
    fg="black"
)
contact_Ibl.grid(row=4, column=0, padx=2, pady=2)

contact_ent = tk.Entry(
    detail_frame,
    bd=7,
    font=('Arial', 15),
    textvariable=contact_var
)
contact_ent.grid(row=4, column=1, padx=2, pady=2)

fathersnm_Ibl = tk.Label(
    detail_frame,
    text="Father's Name",
    font=("Arial", 15, "bold"),
    bg="lightgrey",
    fg="black"
)
fathersnm_Ibl.grid(row=5, column=0, padx=2, pady=2)

fathersnm_ent = tk.Entry(
    detail_frame,
    bd=7,
    font=('Arial', 15),
    textvariable=fathers_var
)
fathersnm_ent.grid(row=5, column=1, padx=2, pady=2)

address_Ibl = tk.Label(
    detail_frame,
    text="Address",
    font=("Arial", 15, "bold"),
    bg="lightgrey",
    fg="black"
)
address_Ibl.grid(row=6, column=0, padx=2, pady=2)

address_ent = tk.Entry(
    detail_frame,
    bd=7,
    font=('Arial', 15),
    textvariable=address_var
)
address_ent.grid(row=6, column=1, padx=2, pady=2)

gender_Ibl = tk.Label(
    detail_frame,
    text="Gender",
    font=("Arial", 15, "bold"),
    bg="lightgrey",
    fg="black"
)
gender_Ibl.grid(row=7, column=0, padx=2, pady=2)

gender_ent = ttk.Combobox(
    detail_frame,
    font=('Arial', 15),
    state="readonly",
    textvariable=gender_var
)
gender_ent['values'] = ("Male", "Female", "Other")
gender_ent.grid(row=7, column=1, padx=2, pady=2)

dob_Ibl = tk.Label(
    detail_frame,
    text="D.O.B",
    font=("Arial", 15, "bold"),
    bg="lightgrey",
    fg="black"
)
dob_Ibl.grid(row=8, column=0, padx=2, pady=2)

dob_ent = tk.Entry(
    detail_frame,
    bd=7,
    font=('Arial', 15),
    textvariable=dob
)
dob_ent.grid(row=8, column=1, padx=2, pady=2)

# ===================

# ============== SEARCH ==========

search_frame = tk.Frame(
    data_frame,
    bg="lightgrey",
    bd=10,
    relief=tk.GROOVE
)
search_frame.pack(side=tk.TOP, fill=tk.X)

search_Ibl = tk.Label(
    search_frame,
    text="Search",
    bg="lightgrey",
    fg="black",
    font=("Arial", 15, "bold")
)
search_Ibl.grid(row=0, column=0, padx=2, pady=2)

search_input = ttk.Combobox(
    search_frame,
    font=('Arial', 14),
    state="readonly",
    textvariable=search_by
)
search_input['values'] = (
    "Name",
    "Father's Name",
    "Address",
    "Roll No",
    "Class",
    "Section",
    "D.O.B",
    "Gender",
    "Contact"
)
search_input.grid(row=0, column=1, padx=12, pady=2)

# lambda delays the function call until the button is clicked.
search_btn = tk.Button(
    search_frame,
    text='Search',
    font=("Arial", 13),
    bd=9,
    width=14,
    bg="lightgrey",
    command=lambda: search_student()
)
search_btn.grid(row=0, column=2, padx=12, pady=2)

showall_btn = tk.Button(
    search_frame,
    text='Show All',
    font=("Arial", 13),
    bd=9,
    width=14,
    bg="lightgrey",
    command=lambda: show_all()
)
showall_btn.grid(row=0, column=3, padx=12, pady=2)

# ===================

# =========== FUNCTIONS ==========

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="sms1",
        port=3306,
        charset="utf8"
    )


def fetch(query=None, params=()):
    try:
        conn = get_connection()
        curr = conn.cursor()

        if query:
            curr.execute(query, params)
        else:
            curr.execute("SELECT * FROM data")

        rows = curr.fetchall()

        student_table.delete(*student_table.get_children())

        for row in rows:
            student_table.insert('', tk.END, values=row)

        curr.close()
        conn.close()

    except pymysql.MySQLError as e:
        messagebox.showerror("Database Error", str(e))


def clear():
    global selected_rollno

    rollno.set("")
    name.set("")
    class_var.set("")
    section_var.set("")
    contact_var.set("")
    fathers_var.set("")
    address_var.set("")
    gender_var.set("")
    dob.set("")

    selected_rollno = None

    student_table.selection_remove(
        student_table.selection()
    )


def validate_details():
    if rollno.get().strip() == "":
        messagebox.showwarning(
            "Input Error",
            "Please enter the student's Roll Number"
        )
        return False

    if name.get().strip() == "":
        messagebox.showwarning(
            "Input Error",
            "Please enter the student's Name"
        )
        return False

    if dob.get().strip() != "":
        try:
            datetime.strptime(dob.get().strip(), "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning(
                "Date Error",
                "Enter Date of Birth in YYYY-MM-DD format"
            )
            return False

    return True


def get_student_values():
    student_dob = dob.get().strip()

    if student_dob == "":
        student_dob = None

    return (
        rollno.get().strip(),
        name.get().strip(),
        class_var.get().strip(),
        section_var.get().strip(),
        contact_var.get().strip(),
        fathers_var.get().strip(),
        address_var.get().strip(),
        gender_var.get().strip(),
        student_dob
    )


def add_student():
    if not validate_details():
        return

    try:
        conn = get_connection()
        curr = conn.cursor()

        # fathersnm matches the actual MySQL column.
        query = """
            INSERT INTO data
            (rollno, name, `class`, section, contact,
             fathersnm, address, gender, dob)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        curr.execute(query, get_student_values())

        conn.commit()

        curr.close()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Student record added successfully!"
        )

        fetch()
        clear()

    except pymysql.MySQLError as e:
        messagebox.showerror("Database Error", str(e))


def select_student(event):
    global selected_rollno

    selected_item = student_table.focus()

    if not selected_item:
        return

    values = student_table.item(
        selected_item,
        "values"
    )

    if not values:
        return

    selected_rollno = values[0]

    rollno.set(values[0])
    name.set(values[1])
    class_var.set(values[2])
    section_var.set(values[3])
    contact_var.set(values[4])
    fathers_var.set(values[5])
    address_var.set(values[6])
    gender_var.set(values[7])
    dob.set(values[8] if values[8] else "")


def update_student():
    global selected_rollno

    if selected_rollno is None:
        messagebox.showwarning(
            "Selection Error",
            "Please select a student record from the table first"
        )
        return

    if not validate_details():
        return

    try:
        conn = get_connection()
        curr = conn.cursor()

        # fathersnm matches the actual MySQL column.
        query = """
            UPDATE data
            SET rollno=%s,
                name=%s,
                `class`=%s,
                section=%s,
                contact=%s,
                fathersnm=%s,
                address=%s,
                gender=%s,
                dob=%s
            WHERE rollno=%s
        """

        values = get_student_values() + (selected_rollno,)

        curr.execute(query, values)

        conn.commit()

        if curr.rowcount == 0:
            messagebox.showwarning(
                "Update",
                "No record was updated. Check the selected student."
            )
        else:
            messagebox.showinfo(
                "Success",
                "Student record updated successfully!"
            )

        curr.close()
        conn.close()

        fetch()
        clear()

    except pymysql.MySQLError as e:
        messagebox.showerror("Database Error", str(e))


def delete_student():
    global selected_rollno

    if selected_rollno is None:
        messagebox.showwarning(
            "Selection Error",
            "Please select a student record from the table first"
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this student record?"
    )

    if not confirm:
        return

    try:
        conn = get_connection()
        curr = conn.cursor()

        query = "DELETE FROM data WHERE rollno=%s"

        curr.execute(query, (selected_rollno,))

        conn.commit()

        curr.close()
        conn.close()

        messagebox.showinfo(
            "Success",
            "Student record deleted successfully!"
        )

        fetch()
        clear()

    except pymysql.MySQLError as e:
        messagebox.showerror("Database Error", str(e))


def search_student():
    selected_field = search_by.get()

    search_columns = {
        "Name": ("name", name.get()),
        "Father's Name": ("fathersnm", fathers_var.get()),
        "Address": ("address", address_var.get()),
        "Roll No": ("rollno", rollno.get()),
        "Class": ("class", class_var.get()),
        "Section": ("section", section_var.get()),
        "D.O.B": ("dob", dob.get()),
        "Gender": ("gender", gender_var.get()),
        "Contact": ("contact", contact_var.get())
    }

    if selected_field not in search_columns:
        messagebox.showwarning(
            "Search Error",
            "Please select a search category"
        )
        return

    column, search_value = search_columns[selected_field]

    if search_value.strip() == "":
        messagebox.showwarning(
            "Search Error",
            "Enter the search value in the corresponding form field"
        )
        return

    query = f"SELECT * FROM data WHERE `{column}` LIKE %s"

    fetch(query, ("%" + search_value.strip() + "%",))


def show_all():
    fetch()


# =========================

# =========== BUTTON FRAME =============

btn_frame = tk.Frame(
    detail_frame,
    bd=10,
    bg="lightgrey",
    relief=tk.GROOVE
)
btn_frame.place(x=10, y=430, width=370, height=115)

add_btn = tk.Button(
    btn_frame,
    bg='lightgrey',
    text='Add',
    bd=7,
    font=('Arial', 13),
    width=12,
    command=add_student
)
add_btn.grid(row=0, column=0, padx=2, pady=2)

update_btn = tk.Button(
    btn_frame,
    bg="lightgrey",
    text='Update',
    bd=7,
    font=('Arial', 13),
    width=12,
    command=update_student
)
update_btn.grid(row=0, column=1, padx=3, pady=2)

delete_btn = tk.Button(
    btn_frame,
    bg='lightgrey',
    text='Delete',
    bd=7,
    font=('Arial', 13),
    width=12,
    command=delete_student
)
delete_btn.grid(row=1, column=0, pady=2)

clear_btn = tk.Button(
    btn_frame,
    bg="lightgrey",
    text='Clear',
    bd=7,
    font=('Arial', 13),
    width=12,
    command=clear
)
clear_btn.grid(row=1, column=1, pady=2)

# ==========================

# ======== DATABASE FRAME ========

main_frame = tk.Frame(
    data_frame,
    bg="lightgrey",
    bd=10,
    relief=tk.GROOVE
)
main_frame.pack(fill=tk.BOTH, expand=True)

y_scrollbar = tk.Scrollbar(
    main_frame,
    orient=tk.VERTICAL
)

x_scrollbar = tk.Scrollbar(
    main_frame,
    orient=tk.HORIZONTAL
)

# ===============================

# ========= TABLE FRAME =========

student_table = ttk.Treeview(
    main_frame,
    columns=(
        "Roll No", "Name", "Class", "Section",
        "Contact", "Father's Name", "Address",
        "Gender", "D.O.B"
    ),
    yscrollcommand=y_scrollbar.set,
    xscrollcommand=x_scrollbar.set,
    show="headings"
)

y_scrollbar.config(command=student_table.yview)
x_scrollbar.config(command=student_table.xview)

y_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
x_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)

student_table.heading("Roll No", text="Roll No")
student_table.heading("Name", text="Name")
student_table.heading("Class", text="Class")
student_table.heading("Section", text="Section")
student_table.heading("Contact", text="Contact")
student_table.heading("Father's Name", text="Father's Name")
student_table.heading("Address", text="Address")
student_table.heading("Gender", text="Gender")
student_table.heading("D.O.B", text="D.O.B")

# ========= COLUMN WIDTH =========

student_table.column("Roll No", width=70)
student_table.column("Name", width=120)
student_table.column("Class", width=80)
student_table.column("Section", width=80)
student_table.column("Contact", width=120)
student_table.column("Father's Name", width=150)
student_table.column("Address", width=150)
student_table.column("Gender", width=100)
student_table.column("D.O.B", width=120)

student_table.pack(fill=tk.BOTH, expand=True)

# Select a student from the table
student_table.bind(
    "<ButtonRelease-1>",
    select_student
)

# =============================

# Load database records
fetch()

win.mainloop()
