import tkinter as tk
from tkinter import ttk, messagebox
import json
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import textwrap
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

DATA_FILE = "student_data.json"

try:
    with open(DATA_FILE, "r") as f:
        student_data = json.load(f)
except:
    student_data = {}

ADMIN_CREDENTIALS = {"admin": "admin123"}
STUDENT_CREDENTIALS = {f"student{i}": f"pass{i}" for i in range(1, 16)}

SUBJECTS = {
    "1": ["Mathematics 1", "Physics", "Chemistry", "English", "C Language", "Basics of computer engineering", "Engineering drawing"],
    "3": ["Mathematics 2", "Operating System", "Database management system", "Digital Electronics", "Data Structures"],
    "4": ["Software Engineering", "Web Technology", "Computer Networks & cyber security", "oops through java", "Computer Organization & Microprocessor"],
    "5": ["Big Data & Cloud Computing", "Android Programming", "Internet of things",
          "Industrial Management & Enterpreneurship", "Python Development"]
}
FACULTY_EMAILS = {s: "lohithanamana@gmail.com" 
                  for subs in SUBJECTS.values() 
                  for s in subs}
def send_email(sub, msg, to, roll):   # ✅ ADD roll here
    sender_email = "lohithanamana@gmail.com"
    sender_password = "peki amby vxux fzcu"
    try:
        subject = f"Low Performance Alert - {sub}"

        body = f"""
        Dear Faculty,

        Student with Roll Number: {roll} has LOW PERFORMANCE in {sub}.

        Please take necessary action.

        Regards,
        Student Performance Prediction System
        """

        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = to
        message["Subject"] = subject

        message.attach(MIMEText(body, "plain"))

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)

        server.send_message(message)
        server.quit()

        print("Email sent to", to)

    except Exception as e:
        print("Email failed:", e)


class StudentPerformanceApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Performance Prediction System")
        self.root.geometry("1200x900")

        self.username = tk.StringVar()
        self.password = tk.StringVar()
        self.current_semester = tk.StringVar()
        self.current_roll = tk.StringVar()
        self.prev_percent = tk.StringVar()
        self.behaviour = tk.StringVar()

        self.entries = {}
        self.home()

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    # ---------------- HOME ----------------
    def home(self):
        self.clear()
        self.username.set("")
        self.password.set("")
        self.current_roll.set("")
        self.current_semester.set("")
        self.prev_percent.set("")
        self.behaviour.set("")

        self.root.configure(bg="#eef6ff")

        tk.Label(self.root, text="Student Performance Prediction System",
                 font=("Arial", 30, "bold"),
                 bg="#eef6ff").pack(pady=40)

        tk.Button(self.root, text="Admin Login",
                  font=("Arial", 22), width=20,
                  bg="#1e90ff", fg="white",
                  command=self.admin_login).pack(pady=20)

        tk.Button(self.root, text="Student Login",
                  font=("Arial", 22), width=20,
                  bg="#2ecc71", fg="white",
                  command=self.student_login).pack(pady=20)

        tk.Button(self.root, text="Logout",
                  font=("Arial", 20), width=15,
                  bg="#ff4d4d", fg="white",
                  command=self.root.destroy).pack(pady=20)

    # ---------------- ADMIN LOGIN ----------------
    def admin_login(self):
        self.clear()
        self.root.configure(bg="#e6f2ff")

        tk.Label(self.root, text="Admin Login",
                 font=("Arial", 26, "bold"),
                 bg="#e6f2ff").pack(pady=20)

        tk.Label(self.root, text="Username", bg="#e6f2ff").pack()
        tk.Entry(self.root, textvariable=self.username,
                 font=("Arial", 14), width=25).pack(pady=5)

        tk.Label(self.root, text="Password", bg="#e6f2ff").pack()
        self.admin_pwd = tk.Entry(self.root, textvariable=self.password,
                                  show="*", font=("Arial", 14), width=25)
        self.admin_pwd.pack(pady=5)

        tk.Checkbutton(self.root, text="Show Password",
                       bg="#e6f2ff",
                       command=lambda: self.admin_pwd.config(
                           show="" if self.admin_pwd.cget("show") == "*" else "*")
                       ).pack()

        tk.Button(self.root, text="Login",
                  font=("Arial", 16, "bold"),
                  width=15,
                  bg="#1e90ff", fg="white",
                  command=self.verify_admin).pack(pady=20)

        tk.Button(self.root, text="Back",
                  width=15,
                  command=self.home).pack(pady=20)

    def verify_admin(self):
        if ADMIN_CREDENTIALS.get(self.username.get()) == self.password.get():
            self.admin_details()
        else:
            messagebox.showerror("Error", "Invalid Admin Credentials")

    # ---------------- ADMIN DETAILS ----------------
    def admin_details(self):
        self.clear()
        self.root.configure(bg="#ffe6f0")

        tk.Label(self.root, text="Enter Student Details",
                 font=("Arial", 24, "bold"),
                 bg="#ffe6f0").pack(pady=20)

        tk.Label(self.root, text="Semester", bg="#ffe6f0").pack()
        ttk.Combobox(self.root, values=list(SUBJECTS.keys()),
                     textvariable=self.current_semester,
                     font=("Arial", 14), width=23).pack(pady=5)

        tk.Label(self.root, text="Roll Number", bg="#ffe6f0").pack()
        tk.Entry(self.root, textvariable=self.current_roll,
                 font=("Arial", 14), width=25).pack(pady=5)

        tk.Button(self.root, text="Next",
                  font=("Arial", 16, "bold"),
                  width=15,
                  bg="#ff66b2", fg="white",
                  command=self.marks_entry).pack(pady=20)

        tk.Button(self.root, text="Back",
                  width=15,
                  command=self.admin_login).pack(pady=20)

    # ---------------- MARKS ENTRY ----------------
    def marks_entry(self):
        self.clear()
        self.root.configure(bg="#e6ffe6")
        self.entries = {}

        subjects = SUBJECTS[self.current_semester.get()]

        tk.Label(self.root, text="Marks Entry",
                 font=("Arial", 24, "bold"),
                 bg="#e6ffe6").pack(pady=10)

        tk.Label(self.root, text="Previous Percentage (Out of 100)",
                 bg="#e6ffe6").pack()
        tk.Entry(self.root, textvariable=self.prev_percent,
                 font=("Arial", 14), width=25).pack(pady=5)

        tk.Label(self.root, text="Behaviour (1-10)",
                 bg="#e6ffe6").pack()
        tk.Entry(self.root, textvariable=self.behaviour,
                 font=("Arial", 14), width=25).pack(pady=5)

        tk.Label(self.root, text="Weekly Test Score (Out of 30)",
                 font=("Arial", 18, "bold"),
                 bg="#e6ffe6").pack(pady=15)

        for s in subjects:
            frame = tk.Frame(self.root, bg="#e6ffe6")
            frame.pack(pady=3)
            tk.Label(frame, text=s, width=35,
                     bg="#e6ffe6").pack(side="left")
            e = tk.Entry(frame, width=30)
            e.pack(side="left")
            self.entries[s] = e

        tk.Button(self.root, text="Predict",
                  font=("Arial", 16, "bold"),
                  width=15,
                  bg="#28a745", fg="white",
                  command=self.predict_admin).pack(pady=20)

        tk.Button(self.root, text="Back",
                  width=15,
                  command=self.admin_details).pack(pady=20)

    def predict_admin(self):
        marks, labels, low_subjects = {}, {}, []
        sem = self.current_semester.get()
        roll = self.current_roll.get()   # ✅ ADD THIS LINE


        for s, e in self.entries.items():
            m = float(e.get())
            marks[s] = m
            if m <= 10:
                labels[s] = "Low Performance"
                low_subjects.append(s)
                send_email(s, "Low Performance", FACULTY_EMAILS[s], roll)


            elif m <= 20:
                labels[s] = "Good Performance"
            else:
                labels[s] = "Excellent Performance"

        student_data[self.current_roll.get()] = {
            "marks": marks,
            "labels": labels,
            "behaviour": float(self.behaviour.get())
        }
        with open(DATA_FILE, "w") as f:
            json.dump(student_data, f)

        self.show_result(marks, labels, low_subjects, True)

    # ---------------- RESULT PAGE ----------------
    def show_result(self, marks, labels, low_subjects, is_admin):
        self.clear()
        self.root.configure(bg="#f0f8ff")

        wrapped_subjects = [textwrap.fill(s, 15) for s in marks.keys()]

        fig, ax = plt.subplots(figsize=(10,5))
        ax.bar(wrapped_subjects, marks.values())
        ax.set_ylim(0,30)
        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig, self.root)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=10)

        for s, l in labels.items():
            color = "red" if "Low" in l else "orange" if "Good" in l else "green"
            tk.Label(self.root, text=f"{s} : {l}",
                     fg=color, bg="#f0f8ff",
                     font=("Arial", 14, "bold")).pack()

        if is_admin and low_subjects:
            tk.Label(self.root,
                     text="Email sent to low performance subject mentor",
                     fg="red", bg="#f0f8ff",
                     font=("Arial", 18, "bold")).pack(pady=10)

        if not is_admin:
            roll = self.current_roll.get()
            if roll in student_data and student_data[roll]["behaviour"] < 5:
                tk.Label(self.root,
                         text="Please improve your behaviour for better academic performance.",
                         fg="blue", bg="#f0f8ff",
                         font=("Arial", 16, "bold")).pack(pady=10)

        btn_frame = tk.Frame(self.root, bg="#f0f8ff")
        btn_frame.pack(pady=20)

        # ✅ BACK → previous page
        if is_admin:
            back_cmd = self.marks_entry
        else:
            back_cmd = self.student_details_page

        tk.Button(btn_frame, text="Back",
                  font=("Arial", 16, "bold"),
                  width=15,
                  command=back_cmd).pack(side="left", padx=15)

        tk.Button(btn_frame, text="Home",
                  font=("Arial", 16, "bold"),
                  width=15,
                  bg="#1e90ff", fg="white",
                  command=self.home).pack(side="left", padx=15)

    # ---------------- STUDENT LOGIN ----------------
    def student_login(self):
        self.clear()
        self.root.configure(bg="#eaffea")

        tk.Label(self.root, text="Student Login",
                 font=("Arial", 26, "bold"),
                 bg="#eaffea").pack(pady=20)

        tk.Label(self.root, text="Username", bg="#eaffea").pack()
        tk.Entry(self.root, textvariable=self.username,
                 font=("Arial", 14), width=25).pack(pady=5)

        tk.Label(self.root, text="Password", bg="#eaffea").pack()
        self.student_pwd = tk.Entry(self.root, textvariable=self.password,
                                    show="*", font=("Arial", 14), width=25)
        self.student_pwd.pack(pady=5)

        # ✅ Show Password added
        tk.Checkbutton(self.root, text="Show Password",
                       bg="#eaffea",
                       command=lambda: self.student_pwd.config(
                           show="" if self.student_pwd.cget("show") == "*" else "*")
                       ).pack()

        tk.Button(self.root, text="Login",
                  font=("Arial", 16, "bold"),
                  width=15,
                  bg="#2ecc71", fg="white",
                  command=self.verify_student).pack(pady=20)

        tk.Button(self.root, text="Back",
                  width=15,
                  command=self.home).pack(pady=20)

    def verify_student(self):
        if STUDENT_CREDENTIALS.get(self.username.get()) == self.password.get():
            self.student_details_page()
        else:
            messagebox.showerror("Error", "Invalid Student Credentials")

    def student_details_page(self):
        self.clear()
        self.root.configure(bg="#eaffea")

        tk.Label(self.root, text="Enter Details",
                 font=("Arial", 24, "bold"),
                 bg="#eaffea").pack(pady=20)

        tk.Label(self.root, text="Semester", bg="#eaffea").pack()
        ttk.Combobox(self.root, values=list(SUBJECTS.keys()),
                     textvariable=self.current_semester,
                     font=("Arial", 14), width=23).pack(pady=5)

        tk.Label(self.root, text="Roll Number", bg="#eaffea").pack()
        tk.Entry(self.root, textvariable=self.current_roll,
                 font=("Arial", 14), width=25).pack(pady=5)

        tk.Button(self.root, text="View Prediction",
                  font=("Arial", 16, "bold"),
                  width=15,
                  bg="#2ecc71", fg="white",
                  command=self.show_student_result).pack(pady=20)

        tk.Button(self.root, text="Back",
                  width=15,
                  command=self.student_login).pack(pady=20)

    def show_student_result(self):
        roll = self.current_roll.get()
        if roll in student_data:
            data = student_data[roll]
            self.show_result(data["marks"], data["labels"], [], False)
        else:
            messagebox.showinfo("Info", "No prediction available. Contact Admin.")


root = tk.Tk()
app = StudentPerformanceApp(root)
root.mainloop()
