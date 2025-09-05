import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
import mysql.connector

# ---------------- MySQL Connection Setup ----------------
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password_here",  # <-- replace with your MySQL password
    database="CSProject",
    charset="utf8mb4"
)
cur = con.cursor()

# ---------------- Main Window Setup ----------------
root = tk.Tk()
root.title("Library Management System")
root.geometry("600x600")

# Enable scrolling with mouse wheel
def on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

# Main frame for scrollable content
main_frame = tk.Frame(root)
main_frame.pack(fill=tk.BOTH, expand=1)

canvas = tk.Canvas(main_frame)
scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=canvas.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

scrollable_frame = tk.Frame(canvas)
scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)
canvas.bind_all("<MouseWheel>", on_mousewheel)
canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=1)


# ---------------- Utility Functions ----------------
def clear_screen():
    for widget in scrollable_frame.winfo_children():
        widget.destroy()

def clear_entries(entries):
    for entry in entries.values():
        entry.delete(0, tk.END)


# ---------------- Main Menu ----------------
def show_main_menu():
    clear_screen()
    tk.Label(scrollable_frame, text="Library Management System",
             font=('Arial', 16, 'bold')).pack(pady=20)

    buttons = [
        ("Insert Book", insert_book_screen),
        ("Insert Student", insert_student_screen),
        ("Issue Book", issue_book_screen),
        ("Return Book", return_book_screen),
        ("Search Issued Books", search_issued_screen),
        ("Remove Student", remove_student_screen)
    ]

    for text, command in buttons:
        tk.Button(scrollable_frame, text=text, command=command,
                  width=25, height=2).pack(pady=10)


# ---------------- Insert Book ----------------
def insert_book_screen():
    clear_screen()
    tk.Label(scrollable_frame, text="Insert Book",
             font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

    fields = [("Book ID", 1), ("Book Name", 2), ("Publication Date (YYYY-MM-DD)", 3),
              ("Author", 4), ("Publisher", 5), ("Price", 6),
              ("Book Type", 7), ("Quantity", 8)]
    entries = {}

    for label, row in fields:
        tk.Label(scrollable_frame, text=label).grid(row=row, column=0, sticky="e", padx=5, pady=5)
        entry = tk.Entry(scrollable_frame)
        entry.grid(row=row, column=1, padx=5, pady=5)
        entries[label] = entry

    def insert_book_action():
        try:
            book_data = [
                int(entries["Book ID"].get()),
                entries["Book Name"].get(),
                entries["Publication Date (YYYY-MM-DD)"].get(),
                entries["Author"].get(),
                entries["Publisher"].get(),
                float(entries["Price"].get()),
                entries["Book Type"].get(),
                int(entries["Quantity"].get())
            ]
            sql = "INSERT INTO books VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
            cur.execute(sql, book_data)
            con.commit()
            messagebox.showinfo("Success", "Book inserted successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

    tk.Button(scrollable_frame, text="Insert", command=insert_book_action).grid(row=9, column=0, pady=10)
    tk.Button(scrollable_frame, text="Clear", command=lambda: clear_entries(entries)).grid(row=9, column=1, pady=10)
    tk.Button(scrollable_frame, text="Exit", command=show_main_menu).grid(row=10, column=0, columnspan=2, pady=10)


# ---------------- Insert Student ----------------
def insert_student_screen():
    clear_screen()
    tk.Label(scrollable_frame, text="Insert Student",
             font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

    fields = [("Name", 1), ("Registration ID", 2), ("Address", 3),
              ("Course", 4), ("Account Number", 5), ("Gender", 6)]
    entries = {}

    for label, row in fields:
        tk.Label(scrollable_frame, text=label).grid(row=row, column=0, sticky="e", padx=5, pady=5)
        entry = tk.Entry(scrollable_frame)
        entry.grid(row=row, column=1, padx=5, pady=5)
        entries[label] = entry

    def insert_student_action():
        try:
            student_data = [
                entries["Name"].get(),
                entries["Registration ID"].get(),
                entries["Address"].get(),
                entries["Course"].get(),
                entries["Account Number"].get(),
                entries["Gender"].get()
            ]
            sql = "INSERT INTO student VALUES (%s, %s, %s, %s, %s, %s)"
            cur.execute(sql, student_data)
            con.commit()
            messagebox.showinfo("Success", "Student inserted successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

    tk.Button(scrollable_frame, text="Insert", command=insert_student_action).grid(row=7, column=0, pady=10)
    tk.Button(scrollable_frame, text="Clear", command=lambda: clear_entries(entries)).grid(row=7, column=1, pady=10)
    tk.Button(scrollable_frame, text="Exit", command=show_main_menu).grid(row=8, column=0, columnspan=2, pady=10)


# ---------------- Issue Book ----------------
def issue_book_screen():
    clear_screen()
    tk.Label(scrollable_frame, text="Issue Book",
             font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

    fields = [("Registration ID", 1), ("Book ID", 2), ("Issue Date (YYYY-MM-DD)", 3),
              ("Return Date (YYYY-MM-DD)", 4), ("Account Number", 5),
              ("Issuer Name", 6), ("Course", 7), ("Volume", 8), ("Edition", 9)]
    entries = {}

    for label, row in fields:
        tk.Label(scrollable_frame, text=label).grid(row=row, column=0, sticky="e", padx=5, pady=5)
        entry = tk.Entry(scrollable_frame)
        entry.grid(row=row, column=1, padx=5, pady=5)
        entries[label] = entry

    def issue_book_action():
        try:
            issue_data = [entries[label].get() for label, _ in fields]
            sql = "INSERT INTO issue VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
            cur.execute(sql, issue_data)
            con.commit()
            messagebox.showinfo("Success", "Book issued successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

    tk.Button(scrollable_frame, text="Issue", command=issue_book_action).grid(row=10, column=0, pady=10)
    tk.Button(scrollable_frame, text="Clear", command=lambda: clear_entries(entries)).grid(row=10, column=1, pady=10)
    tk.Button(scrollable_frame, text="Exit", command=show_main_menu).grid(row=11, column=0, columnspan=2, pady=10)


# ---------------- Return Book ----------------
def return_book_screen():
    clear_screen()
    tk.Label(scrollable_frame, text="Return Book",
             font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

    fields = [("Registration ID", 1), ("Return Date (YYYY-MM-DD)", 2)]
    entries = {}

    for label, row in fields:
        tk.Label(scrollable_frame, text=label).grid(row=row, column=0, sticky="e", padx=5, pady=5)
        entry = tk.Entry(scrollable_frame)
        entry.grid(row=row, column=1, padx=5, pady=5)
        entries[label] = entry

    def return_book_action():
        try:
            regno = entries["Registration ID"].get()
            return_date = entries["Return Date (YYYY-MM-DD)"].get()

            sql = """
                SELECT i.bookid, i.issue_date, i.return_date, b.price
                FROM issue i
                JOIN books b ON i.bookid = b.bookid
                WHERE i.regno = %s
            """
            cur.execute(sql, (regno,))
            result = cur.fetchone()
            cur.fetchall()  # clear buffer

            if result:
                due_date = result[2]
                if datetime.strptime(return_date, "%Y-%m-%d").date() > due_date:
                    messagebox.showinfo("Late Return", f"Book returned late! Fine: ₹{result[3]}")
                else:
                    messagebox.showinfo("On Time", "Book returned on time.")

                cur.execute("DELETE FROM issue WHERE regno = %s", (regno,))
                con.commit()
                messagebox.showinfo("Success", "Book returned successfully!")
            else:
                messagebox.showerror("Error", "No records found.")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

    tk.Button(scrollable_frame, text="Return", command=return_book_action).grid(row=3, column=0, pady=10)
    tk.Button(scrollable_frame, text="Clear", command=lambda: clear_entries(entries)).grid(row=3, column=1, pady=10)
    tk.Button(scrollable_frame, text="Exit", command=show_main_menu).grid(row=4, column=0, columnspan=2, pady=10)


# ---------------- Search Issued Books ----------------
def search_issued_screen():
    clear_screen()
    tk.Label(scrollable_frame, text="Search Issued Books",
             font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

    tk.Label(scrollable_frame, text="Book ID").grid(row=1, column=0, sticky="e", padx=5, pady=5)
    book_id_entry = tk.Entry(scrollable_frame)
    book_id_entry.grid(row=1, column=1, padx=5, pady=5)

    def search_issued_action():
        try:
            book_id = int(book_id_entry.get())
            sql = """
                SELECT i.bookid, s.name, s.regno, s.gender, i.issue_date, i.return_date
                FROM student s
                JOIN issue i ON s.regno = i.regno
                WHERE i.bookid = %s
            """
            cur.execute(sql, (book_id,))
            results = cur.fetchall()

            if results:
                result_str = "\n".join([str(row) for row in results])
                messagebox.showinfo("Search Results", result_str)
            else:
                messagebox.showinfo("No Records", f"No records found for Book ID: {book_id}")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

    tk.Button(scrollable_frame, text="Search", command=search_issued_action).grid(row=2, column=0, pady=10)
    tk.Button(scrollable_frame, text="Clear", command=lambda: book_id_entry.delete(0, tk.END)).grid(row=2, column=1, pady=10)
    tk.Button(scrollable_frame, text="Exit", command=show_main_menu).grid(row=3, column=0, columnspan=2, pady=10)


# ---------------- Remove Student ----------------
def remove_student_screen():
    clear_screen()
    tk.Label(scrollable_frame, text="Remove Student",
             font=('Arial', 14, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

    fields = [("Registration ID", 1), ("Name", 2)]
    entries = {}

    for label, row in fields:
        tk.Label(scrollable_frame, text=label).grid(row=row, column=0, sticky="e", padx=5, pady=5)
        entry = tk.Entry(scrollable_frame)
        entry.grid(row=row, column=1, padx=5, pady=5)
        entries[label] = entry

    def remove_student_action():
        try:
            regno = entries["Registration ID"].get()
            name = entries["Name"].get()
            sql = "DELETE FROM student WHERE regno = %s AND name = %s"
            cur.execute(sql, (regno, name))
            con.commit()
            messagebox.showinfo("Success", "Student removed successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

    tk.Button(scrollable_frame, text="Remove", command=remove_student_action).grid(row=3, column=0, pady=10)
    tk.Button(scrollable_frame, text="Clear", command=lambda: clear_entries(entries)).grid(row=3, column=1, pady=10)
    tk.Button(scrollable_frame, text="Exit", command=show_main_menu).grid(row=4, column=0, columnspan=2, pady=10)


# ---------------- Start App ----------------
show_main_menu()
root.mainloop()
