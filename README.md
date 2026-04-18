# 🏥 Medical Record Management System

A cloud-integrated desktop application built with **Python, Tkinter and SQLite** to manage hospital patient records, generate PDF reports, and backup data to **Google Drive**.

---

## Features

- Add, Update, Delete, Search patient records
- Search by Patient ID, Name, Doctor, or Ward
- Generate professional PDF reports with one click
- Upload database backup to Google Drive (cloud)
- Animated heading with color effects
- Scrollable data table with all patient fields
- Green & White medical theme

---

## Project Structure

```
medical_record_system/
│
├── main.py                  # Main application (run this)
├── create_db.py             # Creates the SQLite database
├── generate_pdf.py          # PDF report generator
├── drive_upload.py          # Google Drive backup module
├── requirements.txt         # Python dependencies
├── medicalrecords.db        # Auto-created on first run
├── credentials.json         # Google Drive API key (setup required)
│
└── image/
    ├── logo.png
    ├── hospital.png
    ├── patient.png
    └── cloud.png
```

---

## Requirements

- Python 3.7 or above
- Pillow
- ReportLab (PDF generation)
- Google API Client (Google Drive backup)

---

## How to Run

### Step 1 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Run the application
```bash
python main.py
```

---

## Google Drive Setup (for cloud backup)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable **Google Drive API**
4. Create credentials → Download as `credentials.json`
5. Place `credentials.json` in the project folder
6. Click **"Upload Backup to Google Drive"** in the app
7. Login with your Google account when prompted

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Desktop GUI |
| SQLite | Local database |
| Pillow | Image handling |
| ReportLab | PDF generation |
| Google Drive API | Cloud backup |

---

## CV Description

> Developed a cloud-integrated Medical Record Management System using Python (Tkinter + SQLite) with features including patient record management, PDF report generation, and automated Google Drive backup. Sole developer. Duration: January 2024 – June 2025.

---

## License

Dissertation/Portfolio project. Free to use for learning purposes.
