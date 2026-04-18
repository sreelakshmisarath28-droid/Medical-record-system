from tkinter import *
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import sqlite3
import os
import random
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'medicalrecords.db')
IMAGE_DIR = os.path.join(BASE_DIR, 'image')

def img_path(filename):
    return os.path.join(IMAGE_DIR, filename)


class MedicalRecordSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Medical Record Management System")
        self.root.geometry("1280x900+0+0")
        self.root.resizable(True, True)
        self.root.configure(bg='white')

        # ---- Variables ----
        self.patient_id_var   = StringVar()
        self.name_var         = StringVar()
        self.age_var          = StringVar()
        self.gender_var       = StringVar()
        self.blood_var        = StringVar()
        self.contact_var      = StringVar()
        self.address_var      = StringVar()
        self.doctor_var       = StringVar()
        self.diagnosis_var    = StringVar()
        self.treatment_var    = StringVar()
        self.admission_var    = StringVar()
        self.discharge_var    = StringVar()
        self.ward_var         = StringVar()
        self.search_var       = StringVar()
        self.search_by_var    = StringVar()

        # ---- Heading ----
        self.txt   = "MEDICAL RECORD MANAGEMENT SYSTEM"
        self.count = 0
        self.text  = ""
        self.colors = ["#1b5e20", "#2e7d32", "#388e3c", "#43a047", "#1b5e20"]

        self.heading = Label(self.root,
                             text=self.txt,
                             font=("times new roman", 28, "bold"),
                             bg="white", fg="#1b5e20", bd=10, relief=RIDGE)
        self.heading.pack(side=TOP, fill=X)

        # Logo
        try:
            logo_img = Image.open(img_path("logo.png")).resize((45, 45), Image.LANCZOS)
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            Button(self.root, image=self.logo_photo, borderwidth=0, bg='white').place(x=15, y=10)
        except Exception:
            pass

        # ---- Top Frame ----
        tp_fr = Frame(self.root, bg='white', bd=8, relief=RIDGE)
        tp_fr.place(x=0, y=65, width=1280, height=420)

        # Left frame — patient info
        lf_fr = LabelFrame(tp_fr, text="Patient Information",
                           font=("times new roman", 13, "bold"),
                           fg="#1b5e20", bg="white", bd=8, relief=RIDGE, padx=15)
        lf_fr.place(x=0, y=5, width=870, height=400)

        # Right frame — cloud & actions
        rg_fr = LabelFrame(tp_fr, text="Actions & Cloud Backup",
                           font=("times new roman", 13, "bold"),
                           fg="#1b5e20", bg="white", bd=8, relief=RIDGE, padx=10)
        rg_fr.place(x=878, y=5, width=380, height=400)

        # ---- LEFT FRAME FIELDS ----
        fields_col1 = [
            ("Patient ID :",    self.patient_id_var,  0),
            ("Patient Name :",  self.name_var,         1),
            ("Age :",           self.age_var,          2),
            ("Contact No. :",   self.contact_var,      3),
            ("Address :",       self.address_var,      4),
            ("Admission Date:", self.admission_var,    5),
            ("Discharge Date:", self.discharge_var,    6),
        ]
        for label_text, var, row in fields_col1:
            Label(lf_fr, text=label_text, font=("times new roman", 11, "bold"),
                  bg="white", fg="black", pady=3).grid(row=row, column=0, sticky=W)
            Entry(lf_fr, textvariable=var, width=22,
                  font=("times new roman", 11, "bold"),
                  fg="black", bg="#f1f8e9", relief=GROOVE, bd=2).grid(row=row, column=1, padx=5)

        # Dropdowns col1
        Label(lf_fr, text="Gender :", font=("times new roman", 11, "bold"),
              bg="white", pady=3).grid(row=0, column=2, sticky=W, padx=(20, 0))
        gender_cb = ttk.Combobox(lf_fr, textvariable=self.gender_var, width=18,
                                  font=("times new roman", 11), state="readonly")
        gender_cb["values"] = ("Select", "Male", "Female", "Other")
        gender_cb.grid(row=0, column=3)
        gender_cb.current(0)

        Label(lf_fr, text="Blood Group :", font=("times new roman", 11, "bold"),
              bg="white", pady=3).grid(row=1, column=2, sticky=W, padx=(20, 0))
        blood_cb = ttk.Combobox(lf_fr, textvariable=self.blood_var, width=18,
                                 font=("times new roman", 11), state="readonly")
        blood_cb["values"] = ("Select", "A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-")
        blood_cb.grid(row=1, column=3)
        blood_cb.current(0)

        Label(lf_fr, text="Ward :", font=("times new roman", 11, "bold"),
              bg="white", pady=3).grid(row=2, column=2, sticky=W, padx=(20, 0))
        ward_cb = ttk.Combobox(lf_fr, textvariable=self.ward_var, width=18,
                                font=("times new roman", 11), state="readonly")
        ward_cb["values"] = ("Select", "General", "ICU", "Emergency", "Paediatric", "Maternity", "Orthopaedic")
        ward_cb.grid(row=2, column=3)
        ward_cb.current(0)

        Label(lf_fr, text="Doctor Name :", font=("times new roman", 11, "bold"),
              bg="white", pady=3).grid(row=3, column=2, sticky=W, padx=(20, 0))
        Entry(lf_fr, textvariable=self.doctor_var, width=20,
              font=("times new roman", 11), fg="black",
              bg="#f1f8e9", relief=GROOVE, bd=2).grid(row=3, column=3)

        Label(lf_fr, text="Diagnosis :", font=("times new roman", 11, "bold"),
              bg="white", pady=3).grid(row=4, column=2, sticky=W, padx=(20, 0))
        Entry(lf_fr, textvariable=self.diagnosis_var, width=20,
              font=("times new roman", 11), fg="black",
              bg="#f1f8e9", relief=GROOVE, bd=2).grid(row=4, column=3)

        Label(lf_fr, text="Treatment :", font=("times new roman", 11, "bold"),
              bg="white", pady=3).grid(row=5, column=2, sticky=W, padx=(20, 0))
        Entry(lf_fr, textvariable=self.treatment_var, width=20,
              font=("times new roman", 11), fg="black",
              bg="#f1f8e9", relief=GROOVE, bd=2).grid(row=5, column=3)

        # Hospital image
        try:
            hosp_img = Image.open(img_path("hospital.png")).resize((260, 100), Image.LANCZOS)
            self.hosp_photo = ImageTk.PhotoImage(hosp_img)
            Label(lf_fr, image=self.hosp_photo, bg="white").grid(row=6, column=2, columnspan=2, pady=5)
        except Exception:
            pass

        # ---- RIGHT FRAME ----
        try:
            cloud_img = Image.open(img_path("cloud.png")).resize((80, 60), Image.LANCZOS)
            self.cloud_photo = ImageTk.PhotoImage(cloud_img)
            Label(rg_fr, image=self.cloud_photo, bg="white").pack(pady=(5, 0))
        except Exception:
            pass

        Label(rg_fr, text="Cloud Backup Status",
              font=("times new roman", 11, "bold"), bg="white", fg="#1b5e20").pack()

        self.status_label = Label(rg_fr, text="Not uploaded yet",
                                   font=("times new roman", 10), bg="white", fg="gray")
        self.status_label.pack(pady=(0, 10))

        btn_style = dict(font=("times new roman", 12, "bold"), width=22, bd=3,
                         relief=RIDGE, activebackground="#1b5e20", activeforeground="white")

        Button(rg_fr, text="Upload Backup to Google Drive",
               command=self.upload_to_drive,
               fg="white", bg="#2e7d32", **btn_style).pack(pady=4)

        Button(rg_fr, text="Generate PDF Report",
               command=self.generate_pdf_report,
               fg="white", bg="#388e3c", **btn_style).pack(pady=4)

        Button(rg_fr, text="Add Patient Record",
               command=self.add_record,
               fg="white", bg="#43a047", **btn_style).pack(pady=4)

        Button(rg_fr, text="Update Record",
               command=self.update_record,
               fg="white", bg="#558b2f", **btn_style).pack(pady=4)

        Button(rg_fr, text="Delete Record",
               command=self.delete_record,
               fg="white", bg="#827717", **btn_style).pack(pady=4)

        Button(rg_fr, text="Clear Fields",
               command=self.clear_fields,
               fg="white", bg="#546e7a", **btn_style).pack(pady=4)

        # ---- Search Bar Frame ----
        search_fr = Frame(self.root, bg="white", bd=6, relief=RIDGE)
        search_fr.place(x=0, y=487, width=1280, height=55)

        Label(search_fr, text="Search By :", font=("times new roman", 13, "bold"),
              fg="#1b5e20", bg="white").grid(row=0, column=0, padx=10)

        self.search_combo = ttk.Combobox(search_fr, textvariable=self.search_by_var,
                                          width=15, font=("times new roman", 12), state="readonly")
        self.search_combo["values"] = ("Select Option", "Patient ID", "Patient Name", "Doctor Name", "Ward")
        self.search_combo.grid(row=0, column=1, padx=5)
        self.search_combo.current(0)

        Entry(search_fr, textvariable=self.search_var,
              font=("times new roman", 13), fg="black", bg="#f1f8e9",
              width=20, relief=GROOVE, bd=2).grid(row=0, column=2, padx=5)

        Button(search_fr, text="Search", command=self.search_record,
               font=("times new roman", 12, "bold"), width=10,
               fg="white", bg="#2e7d32", bd=3, relief=RIDGE,
               activebackground="#1b5e20").grid(row=0, column=3, padx=5)

        Button(search_fr, text="Show All", command=self.fetch_records,
               font=("times new roman", 12, "bold"), width=10,
               fg="white", bg="#388e3c", bd=3, relief=RIDGE,
               activebackground="#1b5e20").grid(row=0, column=4, padx=5)

        Button(search_fr, text="Exit", command=self.root.quit,
               font=("times new roman", 12, "bold"), width=8,
               fg="white", bg="#c62828", bd=3, relief=RIDGE).grid(row=0, column=5, padx=20)

        # ---- Data Table ----
        table_fr = Frame(self.root, bg="white", bd=6, relief=RIDGE)
        table_fr.place(x=0, y=544, width=1280, height=260)

        scroll_x = ttk.Scrollbar(table_fr, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_fr, orient=VERTICAL)

        cols = ("patient_id", "name", "age", "gender", "blood", "contact",
                "address", "doctor", "diagnosis", "treatment",
                "admission", "discharge", "ward")

        self.table = ttk.Treeview(table_fr, columns=cols,
                                   xscrollcommand=scroll_x.set,
                                   yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.table.xview)
        scroll_y.config(command=self.table.yview)

        headings = ["Patient ID", "Patient Name", "Age", "Gender", "Blood Group",
                    "Contact", "Address", "Doctor", "Diagnosis", "Treatment",
                    "Admission Date", "Discharge Date", "Ward"]

        self.table["show"] = "headings"
        for col, head in zip(cols, headings):
            self.table.heading(col, text=head)
            self.table.column(col, width=110)

        style = ttk.Style()
        style.configure("Treeview.Heading", font=("times new roman", 10, "bold"),
                         foreground="#1b5e20")

        self.table.pack(fill=BOTH, expand=1)
        self.table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_records()
        self.slider()
        self.heading_color()

    # ---- CRUD Operations ----

    def add_record(self):
        if self.patient_id_var.get() == "" or self.name_var.get() == "":
            messagebox.showerror("Error", "Patient ID and Name are required!")
            return
        try:
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute("""INSERT INTO PatientRecords VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                        (self.patient_id_var.get(), self.name_var.get(),
                         self.age_var.get(), self.gender_var.get(),
                         self.blood_var.get(), self.contact_var.get(),
                         self.address_var.get(), self.doctor_var.get(),
                         self.diagnosis_var.get(), self.treatment_var.get(),
                         self.admission_var.get(), self.discharge_var.get(),
                         self.ward_var.get()))
            conn.commit()
            conn.close()
            self.fetch_records()
            self.clear_fields()
            messagebox.showinfo("Success", "Patient record added successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")

    def fetch_records(self):
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FROM PatientRecords")
        rows = cur.fetchall()
        conn.close()
        self.table.delete(*self.table.get_children())
        for row in rows:
            self.table.insert("", END, values=row)

    def get_cursor(self, event=""):
        cursor_row = self.table.focus()
        content = self.table.item(cursor_row)
        row = content["values"]
        if row:
            self.patient_id_var.set(row[0])
            self.name_var.set(row[1])
            self.age_var.set(row[2])
            self.gender_var.set(row[3])
            self.blood_var.set(row[4])
            self.contact_var.set(row[5])
            self.address_var.set(row[6])
            self.doctor_var.set(row[7])
            self.diagnosis_var.set(row[8])
            self.treatment_var.set(row[9])
            self.admission_var.set(row[10])
            self.discharge_var.set(row[11])
            self.ward_var.set(row[12])

    def update_record(self):
        if self.patient_id_var.get() == "":
            messagebox.showerror("Error", "Patient ID is required!")
            return
        try:
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute("""UPDATE PatientRecords SET PATIENT_NAME=?,AGE=?,GENDER=?,
                BLOOD_GROUP=?,CONTACT=?,ADDRESS=?,DOCTOR_NAME=?,DIAGNOSIS=?,
                TREATMENT=?,ADMISSION_DATE=?,DISCHARGE_DATE=?,WARD=?
                WHERE PATIENT_ID=?""",
                        (self.name_var.get(), self.age_var.get(),
                         self.gender_var.get(), self.blood_var.get(),
                         self.contact_var.get(), self.address_var.get(),
                         self.doctor_var.get(), self.diagnosis_var.get(),
                         self.treatment_var.get(), self.admission_var.get(),
                         self.discharge_var.get(), self.ward_var.get(),
                         self.patient_id_var.get()))
            conn.commit()
            conn.close()
            self.fetch_records()
            self.clear_fields()
            messagebox.showinfo("Success", "Record updated successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")

    def delete_record(self):
        if self.patient_id_var.get() == "":
            messagebox.showerror("Error", "Please select a record to delete!")
            return
        confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this record?")
        if confirm:
            try:
                conn = sqlite3.connect(DB_PATH)
                cur = conn.cursor()
                cur.execute("DELETE FROM PatientRecords WHERE PATIENT_ID=?",
                            (self.patient_id_var.get(),))
                conn.commit()
                conn.close()
                self.fetch_records()
                self.clear_fields()
                messagebox.showinfo("Success", "Record deleted successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Error: {str(e)}")

    def clear_fields(self):
        for var in [self.patient_id_var, self.name_var, self.age_var,
                    self.gender_var, self.blood_var, self.contact_var,
                    self.address_var, self.doctor_var, self.diagnosis_var,
                    self.treatment_var, self.admission_var, self.discharge_var,
                    self.ward_var]:
            var.set("")

    def search_record(self):
        if self.search_combo.get() == "Select Option":
            messagebox.showerror("Error", "Please select a search option!")
            return
        col_map = {
            "Patient ID":    "PATIENT_ID",
            "Patient Name":  "PATIENT_NAME",
            "Doctor Name":   "DOCTOR_NAME",
            "Ward":          "WARD"
        }
        col = col_map.get(self.search_combo.get(), "PATIENT_NAME")
        try:
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute(f"SELECT * FROM PatientRecords WHERE {col} LIKE ?",
                        (f"%{self.search_var.get()}%",))
            rows = cur.fetchall()
            conn.close()
            self.table.delete(*self.table.get_children())
            for row in rows:
                self.table.insert("", END, values=row)
            if not rows:
                messagebox.showinfo("Search", "No records found!")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")

    # ---- PDF Generation ----
    def generate_pdf_report(self):
        try:
            from generate_pdf import generate_pdf
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute("SELECT * FROM PatientRecords")
            rows = cur.fetchall()
            conn.close()

            save_path = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf")],
                initialfile=f"Medical_Report_{datetime.now().strftime('%Y%m%d')}.pdf"
            )
            if save_path:
                generate_pdf(rows, save_path)
                messagebox.showinfo("Success", f"PDF Report saved to:\n{save_path}")
        except Exception as e:
            messagebox.showerror("Error", f"PDF Error: {str(e)}")

    # ---- Google Drive Upload ----
    def upload_to_drive(self):
        try:
            from drive_upload import upload_to_drive
            self.status_label.config(text="Uploading...", fg="orange")
            self.root.update()
            filename = f"MedicalBackup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
            success, message = upload_to_drive(DB_PATH, filename)
            if success:
                self.status_label.config(text="Uploaded successfully!", fg="green")
                messagebox.showinfo("Google Drive", message)
            else:
                self.status_label.config(text="Upload failed", fg="red")
                messagebox.showwarning("Google Drive",
                    f"{message}\n\nNote: To enable Google Drive backup, place your credentials.json file in the project folder.")
        except Exception as e:
            self.status_label.config(text="Upload failed", fg="red")
            messagebox.showerror("Error", f"Drive Error: {str(e)}")

    # ---- Animations ----
    def slider(self):
        if self.count >= len(self.txt):
            self.count = -1
            self.text = ""
        else:
            self.text = self.text + self.txt[self.count]
            self.heading.config(text=self.text)
        self.count += 1
        self.heading.after(150, self.slider)

    def heading_color(self):
        fg = random.choice(self.colors)
        self.heading.config(fg=fg)
        self.heading.after(800, self.heading_color)


if __name__ == '__main__':
    from create_db import create_database
    create_database()
    root = Tk()
    app = MedicalRecordSystem(root)
    root.mainloop()
