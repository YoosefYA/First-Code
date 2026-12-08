import tkinter
from tkinter import ttk
from tkinter import messagebox

#Defining main window and frame
window = tkinter.Tk()
window.title("IB DP Course Registration System")

frame = tkinter.Frame(window)
frame.pack()

#Initializing the first Lable Frame that collects student information
student_info_frame = tkinter.LabelFrame(frame, text="Student Information")
student_info_frame.grid(row=0, column=0)

#First Row of the student information label frame, which includes the lables of Firstname Lastname and StudentID
student_ID_label = tkinter.Label(student_info_frame, text="Student ID")
student_ID_label.grid(row=0, column=0)

first_name_label = tkinter.Label(student_info_frame, text="First Name")
first_name_label.grid(row=0, column=1)

last_name_label = tkinter.Label(student_info_frame, text="Last Name")
last_name_label.grid(row=0, column=2)

#Second Row of the student information label frame, which includes the data entries for the previous row
student_ID_entry = tkinter.Entry(student_info_frame)
student_ID_entry.grid(row=1, column=0)

first_name_entry = tkinter.Entry(student_info_frame)
first_name_entry.grid(row=1, column=1)

last_name_entry = tkinter.Entry(student_info_frame)
last_name_entry.grid(row=1, column=2)

#Third Row of the student information label frame, which includes the label for Year, Diploma Pathway and Age
year_label = tkinter.Label(student_info_frame, text="Year/ Cohort")
year_label.grid(row= 2, column=0)

path_label = tkinter.Label(student_info_frame, text="Diploma Pathway")
path_label.grid(row= 2, column=1)

age_label = tkinter.Label(student_info_frame, text="Age")
age_label.grid(row= 2, column=2)

#Fourth Row of the student information label frame, which includes the entries for the past row
year_combobox = ttk.Combobox(student_info_frame, values=["DP1", "DP2"])
year_combobox.grid(row= 3, column=0)

path_combobox = ttk.Combobox(student_info_frame, values=["Full Diploma", "Course Candidate"])
path_combobox.grid(row= 3, column=1)

age_spinbox = tkinter.Spinbox(student_info_frame, from_= 15, to=20)
age_spinbox.grid(row=3, column=2)

#Creating margins for the windows
for widget in student_info_frame.winfo_children():
    widget.grid_configure(padx=10, pady=5)

#Calling the window main loop to start the program
window.mainloop()