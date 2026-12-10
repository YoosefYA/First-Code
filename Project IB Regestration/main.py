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
student_info_frame.grid(row=0, column=0, padx=20, pady=20, sticky="news")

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

#Initializing the second Label frame that is going to include the IB subject selection
subject_select_frame = tkinter.LabelFrame(frame, text="IB Subject Selection (Groups 1 - 6)")
subject_select_frame.grid(row=1, column=0, padx=20, pady=20, sticky="news")

#First Row of the subject selection label frame, which includes the main labels
subject_group_label = tkinter.Label(subject_select_frame, text="Subject Group")
subject_group_label.grid(row=0, column=0)

course_label = tkinter.Label(subject_select_frame, text="Course Selection")
course_label.grid(row=0, column=1)

level_label = tkinter.Label(subject_select_frame, text="Level")
level_label.grid(row=0, column=2)

#Second Row for Group 1
group_1_label = tkinter.Label(subject_select_frame, text="Group 1 (Language & Literature)")
group_1_label.grid(row=1, column=0)

group_1_combo = ttk.Combobox(subject_select_frame, values=["English A: Lang & Lit", "Chinese A: Lang & Lit", "English A: Literature"])
group_1_combo.grid(row=1, column=1)

group_1_var = tkinter.StringVar(value="HL")
group_1_radio_hl = tkinter.Radiobutton(subject_select_frame, value="HL", text="HL", variable=group_1_var)
group_1_radio_hl.grid(row=1, column=2)
group_1_radio_sl = tkinter.Radiobutton(subject_select_frame, value="SL", text="SL", variable=group_1_var)
group_1_radio_sl.grid(row=1, column=3)

#Third Row for Group 2
group_2_label = tkinter.Label(subject_select_frame, text="Group 2 (Language Acquisition)")
group_2_label.grid(row=2, column=0)

group_2_combo = ttk.Combobox(subject_select_frame, values=["Mandarin B", "Spanish B", "French B", "Mandarin ab initio", "English B"])
group_2_combo.grid(row=2, column=1)

group_2_var = tkinter.StringVar(value="HL")
group_2_radio_hl = tkinter.Radiobutton(subject_select_frame, value="HL", text="HL", variable=group_2_var)
group_2_radio_hl.grid(row=2, column=2)
group_2_radio_sl = tkinter.Radiobutton(subject_select_frame, value="SL", text="SL", variable=group_2_var)
group_2_radio_sl.grid(row=2, column=3)

#Fourth Row for Group 3
group_3_label = tkinter.Label(subject_select_frame, text="Group 3 (Individuals & Societies)")
group_3_label.grid(row=3, column=0)

group_3_combo = ttk.Combobox(subject_select_frame, values=["Economics", "History", "Psychology", "Business Management", "Global Politics"])
group_3_combo.grid(row=3, column=1)

group_3_var = tkinter.StringVar(value="HL")
group_3_radio_hl = tkinter.Radiobutton(subject_select_frame, value="HL", text="HL", variable=group_3_var)
group_3_radio_hl.grid(row=3, column=2)
group_3_radio_sl = tkinter.Radiobutton(subject_select_frame, value="SL", text="SL", variable=group_3_var)
group_3_radio_sl.grid(row=3, column=3)

#Fifth Row for Group 4
group_4_label = tkinter.Label(subject_select_frame, text="Group 4 (Sciences)")
group_4_label.grid(row=4, column=0)

group_4_combo = ttk.Combobox(subject_select_frame, values=["Computer Science", "Physics", "Chemistry", "Biology", "ESS"])
group_4_combo.grid(row=4, column=1)

group_4_var = tkinter.StringVar(value="SL")
group_4_radio_hl = tkinter.Radiobutton(subject_select_frame, value="HL", text="HL", variable=group_4_var)
group_4_radio_hl.grid(row=4, column=2)
group_4_radio_sl = tkinter.Radiobutton(subject_select_frame, value="SL", text="SL", variable=group_4_var)
group_4_radio_sl.grid(row=4, column=3)

#Sixth Row for Group 5
group_5_label = tkinter.Label(subject_select_frame, text="Group 5 (Mathematics)")
group_5_label.grid(row=5, column=0)

group_5_combo = ttk.Combobox(subject_select_frame, values=["Mathematics: Analysis & Approaches (AA)", "Mathematics: Applications & Interpretation (AI)"])
group_5_combo.grid(row=5, column=1)

group_5_var = tkinter.StringVar(value="SL")
group_5_radio_hl = tkinter.Radiobutton(subject_select_frame, value="HL", text="HL", variable=group_5_var)
group_5_radio_hl.grid(row=5, column=2)
group_5_radio_sl = tkinter.Radiobutton(subject_select_frame, value="SL", text="SL", variable=group_5_var)
group_5_radio_sl.grid(row=5, column=3)

#Seventh Row for Group 6
group_6_label = tkinter.Label(subject_select_frame, text="Group 6 (The Arts / Elective)")
group_6_label.grid(row=6, column=0)

group_6_combo = ttk.Combobox(subject_select_frame, values=["Visual Arts", "Music", "Film", "Theatre",
                                                           "English A: Lang & Lit", "Chinese A: Lang & Lit", "English A: Literature",
                                                           "Mandarin B", "Spanish B", "French B", "Mandarin ab initio", "English B",
                                                           "Economics", "History", "Psychology", "Business Management", "Global Politics",
                                                           "Computer Science", "Physics", "Chemistry", "Biology", "ESS "])
group_6_combo.grid(row=6, column=1)

group_6_var = tkinter.StringVar(value="SL")
group_6_radio_hl = tkinter.Radiobutton(subject_select_frame, value="HL", text="HL", variable=group_6_var)
group_6_radio_hl.grid(row=6, column=2)
group_6_radio_sl = tkinter.Radiobutton(subject_select_frame, value="SL", text="SL", variable=group_6_var)
group_6_radio_sl.grid(row=6, column=3)

#Creating margins for the windows
for widget in student_info_frame.winfo_children():
    widget.grid_configure(padx=10, pady=5)

for widget in subject_select_frame.winfo_children():
    widget.grid_configure(padx=10, pady=5)


#Calling the window main loop to start the program
window.mainloop()