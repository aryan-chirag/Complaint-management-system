# Campus Complaint Management System (CLI)

A simple Command-Line Interface (CLI) based Campus Complaint Management System written in Python.  
It allows students to register complaints and administrators to view, update, delete, and analyze complaints stored in a JSON file.

---

## 📌 Features

- Register new complaints with:
  - Student name & ID  
  - Category (Hostel, Mess, Classroom, Lab, Administration, Others)  
  - Priority (Low, Medium, High)  
  - Title & description  
- View all complaints
- Filter complaints:
  - By status (OPEN, IN_PROGRESS, RESOLVED, CLOSED)
  - By category
- Update complaint status
- Delete complaints
- Basic reports & analytics:
  - Total complaints
  - Count by status
  - Count by category
  - High-priority pending complaints

All data is persisted in a complaints.json file.

---

## 🧾 Data Model

Each complaint is stored as a JSON object with the following fields:

- id – Unique complaint ID (CMP-1, CMP-2, …)
- student_name
- student_id
- category – One of:
  - Hostel, Mess, Classroom, Lab, Administration, Others
- priority – One of:
  - Low, Medium, High
- title
- description
- status – One of:
  - OPEN, IN_PROGRESS, RESOLVED, CLOSED
- created_at – Timestamp when complaint was created
- updated_at – Timestamp of last update

All complaints are stored as a list in complaints.json.

---

## 🛠️ Requirements

- Python 3.x

No external dependencies are required (only the Python standard library is used: json, os, and datetime).

---

## ▶️ How to Run

1.Run the Python script from the terminal:

python main.py

2.You will see the main menu:

===== CAMPUS COMPLAINT MANAGEMENT SYSTEM =====
1. Register New Complaint
2. View All Complaints
3. View Complaints by Status
4. View Complaints by Category
5. Update Complaint Status
6. Delete Complaint
7. Reports & Analytics
8. Exit
Enter your choice:
