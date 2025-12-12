import tkinter as tk
from tkinter import ttk, messagebox

# ============================
#     Merge Sort Algorithm
# ============================
def merge_sort(arr, reverse=False):
    if len(arr) > 1:
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]

        merge_sort(left, reverse)
        merge_sort(right, reverse)

        i = j = k = 0

        while i < len(left) and j < len(right):
            if reverse:
                condition = left[i][1] >= right[j][1]
            else:
                condition = left[i][1] <= right[j][1]

            if condition:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1

            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1
    
    return arr


# ============================
#   Function to Calculate Rating
# ============================
def get_rating(grade):
    if grade >= 89:
        return "A"
    elif grade >= 80:
        return "B"
    elif grade >= 70:
        return "C"
    elif grade >= 60:
        return "D"
    elif grade < 50:
        return "F (Fail)"
    else:
        return "Pass"



root = tk.Tk()
root.title("Student Grades Sorting - Merge Sort Project")
root.geometry("600x550")
root.config(bg="#eef2f3")

title = tk.Label(root, text="Student Grades - Merge Sort", 
                 font=("Arial", 20, "bold"), bg="#eef2f3", fg="#1a3d6f")
title.pack(pady=15)


students = [
    ["Zeyad", 95],
    ["Ali", 72],
    ["Mona", 48],
    ["Sara", 88],
    ["Omar", 61],
]



frame = tk.Frame(root, bg="#eef2f3")
frame.pack(pady=10)

tk.Label(frame, text="Student Name:", font=("Arial", 14), bg="#eef2f3").grid(row=0, column=0, padx=5, pady=5)
name_entry = tk.Entry(frame, font=("Arial", 14), width=20)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Grade:", font=("Arial", 14), bg="#eef2f3").grid(row=1, column=0, padx=5, pady=5)
grade_entry = tk.Entry(frame, font=("Arial", 14), width=20)
grade_entry.grid(row=1, column=1)


# ============================
#      Table 
# ============================

table = ttk.Treeview(root, columns=("name", "grade", "rating"), show="headings", height=12)
table.heading("name", text="Name")
table.heading("grade", text="Grade")
table.heading("rating", text="Rating")

table.column("name", width=200, anchor="center")
table.column("grade", width=100, anchor="center")
table.column("rating", width=120, anchor="center")

table.pack(pady=20)


# ============================
#    Functions for Buttons
# ============================

def update_table():
    for row in table.get_children():
        table.delete(row)

    for s in students:
        table.insert("", "end", values=(s[0], s[1], get_rating(s[1])))


def add_student():
    name = name_entry.get()
    grade = grade_entry.get()

    if name == "" or grade == "":
        messagebox.showerror("Error", "Please enter student name and grade.")
        return

    try:
        grade = int(grade)
    except:
        messagebox.showerror("Error", "Grade must be a number.")
        return

    students.append([name, grade])
    update_table()

    name_entry.delete(0, tk.END)
    grade_entry.delete(0, tk.END)


def sort_ascending():
    merge_sort(students, reverse=False)
    update_table()


def sort_descending():
    merge_sort(students, reverse=True)
    update_table()


# ============================
#     Buttons
# ============================

btn_frame = tk.Frame(root, bg="#eef2f3")
btn_frame.pack(pady=10)

add_btn = tk.Button(btn_frame, text="Add Student", font=("Arial", 14), 
                    bg="#bdf7c1", width=12, command=add_student)
add_btn.grid(row=0, column=0, padx=10)

asc_btn = tk.Button(btn_frame, text="Sort Ascending", font=("Arial", 14), 
                    bg="#c7d8ff", width=14, command=sort_ascending)
asc_btn.grid(row=0, column=1, padx=10)

desc_btn = tk.Button(btn_frame, text="Sort Descending", font=("Arial", 14), 
                     bg="#ffb3b3", width=14, command=sort_descending)
desc_btn.grid(row=0, column=2, padx=10)



update_table()

root.mainloop()
