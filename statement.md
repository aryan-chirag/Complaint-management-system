# Project Statement — Campus Complaint Management System

## 🎯 Objective

To build a terminal-based complaint management system that enables students to report campus issues and administrators to manage and track these complaints efficiently, using persistent storage through a JSON file.

---

## 📌 Problem Description

College campuses often face recurring issues related to hostels, mess services, classrooms, labs, and administration.  
Most of these complaints remain unrecorded, untracked, or unresolved, leading to student dissatisfaction.

### Required Solution:

Create a Complaint Management System that:
- Stores complaints with unique IDs
- Stores student identity and complaint details
- Allows viewing, filtering, updating, and deleting complaints
- Persists data across program restarts using a JSON storage file
- Provides analytical statistics on complaints

---

## 🧾 Functional Requirements

### 🎓 Student Actions
- Register a new complaint by providing:
  - Name
  - Student ID
  - Category
  - Priority
  - Title
  - Detailed description

### 🛠 Administrator Actions
- View all complaints
- Filter complaints:
  - by status
  - by category
- Update complaint status:
  - OPEN
  - IN_PROGRESS
  - RESOLVED
  - CLOSED
- Delete a complaint record
- Generate reports and analytics

---

## 🔎 System Features Summary

| Feature | Description |
|--------|-------------|
| Persistent Storage | All complaints saved in complaints.json |
| Auto ID Generation | IDs like CMP-1, CMP-2, ... |
| Categories | Hostel, Mess, Classroom, Lab, Administration, Others |
| Priorities | Low, Medium, High |
| Statuses | OPEN, IN_PROGRESS, RESOLVED, CLOSED |
| Analytics | Total, by status, by category, pending high-priority |

---


