import sqlite3
import os

def create_database():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'medicalrecords.db')
    database = sqlite3.connect(db_path)
    cur = database.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS PatientRecords(
        PATIENT_ID text PRIMARY KEY,
        PATIENT_NAME text,
        AGE text,
        GENDER text,
        BLOOD_GROUP text,
        CONTACT text,
        ADDRESS text,
        DOCTOR_NAME text,
        DIAGNOSIS text,
        TREATMENT text,
        ADMISSION_DATE text,
        DISCHARGE_DATE text,
        WARD text
    )""")
    database.commit()
    database.close()
    print("Medical Records Database created successfully!")

if __name__ == "__main__":
    create_database()
