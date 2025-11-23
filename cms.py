import json 
import os

from datetime import datetime
DATA_FILE = "complaints.json" 
FIELDNAMES = [
    "id",
    "student_name",
    "student_id",
    "category",
    "priority",
    "title",
    "description",
    "status",
    "created_at",
    "updated_at"
]

CATEGORIES = {
    "1": "Hostel",
    "2": "Mess",
    "3": "Classroom",
    "4": "Lab",
    "5": "Administration",
    "6": "Others"
}

PRIORITIES = {
    "1": "Low",
    "2": "Medium",
    "3": "High"
}

STATUSES = ["OPEN", "IN_PROGRESS", "RESOLVED", "CLOSED"]


# --- Storage Functions ---

def init_storage():
    """Create JSON file with an empty list if it does not exist."""
    if not os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                # Initialize JSON file with an empty list structure
                json.dump([], f, indent=4) 
        except IOError as e:
            print(f"CRITICAL ERROR: Could not create storage file: {e}")

def load_complaints():
    """Loads all complaint records from the JSON file."""
    complaints = []
    if not os.path.exists(DATA_FILE):
        return complaints
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            # Use json.load to read the list of dictionaries
            complaints = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError, Exception) as e:
        # Handle cases where the file exists but is empty or corrupted JSON
        print(f"WARNING: Error loading complaints from JSON file ({e}). Starting with an empty list.")
        complaints = []
    return complaints


def save_complaints(complaints):
    """Saves the current list of complaints back to the JSON file."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            # Use json.dump to write the list of dictionaries
            json.dump(complaints, f, indent=4)
    except IOError as e:
        print(f"CRITICAL ERROR: Failed to save complaints to disk: {e}")


# --- Helper Functions ---

def generate_new_id(complaints):
    """Simple numeric ID like CMP-1, CMP-2, ..."""
    if not complaints:
        return "CMP-1"
    # Ensure safe extraction of ID numbers
    last_ids = []
    for c in complaints:
        if c.get("id", "").startswith("CMP-"):
            try:
                last_ids.append(int(c["id"].split("-")[1]))
            except ValueError:
                continue 
                
    next_num = max(last_ids) + 1 if last_ids else 1
    return f"CMP-{next_num}"


def choose_from_menu(options_dict, prompt):
    while True:
        print(prompt)
        for key, value in options_dict.items():
            print(f"{key}. {value}")
        choice = input("Enter choice: ").strip()
        if choice in options_dict:
            return options_dict[choice]
        print("Invalid choice. Please try again.\n")


# --- Core Complaint Functions---

def register_complaint():
    complaints = load_complaints()

    print("\n===== REGISTER NEW COMPLAINT =====")
    student_name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    category = choose_from_menu(CATEGORIES, "\nSelect Category:")
    priority = choose_from_menu(PRIORITIES, "\nSelect Priority:")

    title = input("\nEnter short title of complaint:\n> ").strip()
    print("\nEnter detailed description of the problem (single line or short paragraph):")
    description = input("> ").strip()

    complaint_id = generate_new_id(complaints)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    complaint = {
        "id": complaint_id,
        "student_name": student_name,
        "student_id": student_id,
        "category": category,
        "priority": priority,
        "title": title,
        "description": description,
        "status": "OPEN",
        "created_at": now,
        "updated_at": now
    }

    complaints.append(complaint)
    save_complaints(complaints)

    print("\nComplaint registered successfully!")
    print(f"Your Complaint ID is: {complaint_id}")
    print("Status: OPEN\n")


def list_complaints(filter_by=None, filter_value=None):
    complaints = load_complaints()
    if filter_by and filter_value:
        complaints = [c for c in complaints if c.get(filter_by) == filter_value]

    if not complaints:
        print("\nNo complaints found.\n")
        return

    print("\n===== COMPLAINTS LIST =====")
    for c in complaints:
        print(f"ID: {c['id']}")
        print(f"Student: {c['student_name']} ({c['student_id']})")
        print(f"Category: {c['category']} | Priority: {c['priority']} | Status: {c['status']}")
        print(f"Title: {c['title']}")
        print(f"Description: {c['description']}")
        print(f"Created: {c['created_at']} | Updated: {c['updated_at']}")
        print("-" * 50)
    print()


def update_complaint_status():
    complaints = load_complaints()
    if not complaints:
        print("\nNo complaints available to update.\n")
        return
    complaint_id = input("\nEnter Complaint ID to update (e.g., CMP-1): ").strip()
    match = None
    for c in complaints:
        if c["id"] == complaint_id:
            match = c
            break

    if not match:
        print("Complaint not found.\n")
        return

    print(f"\nCurrent status: {match['status']}")
    print("Choose new status:")
    for i, st in enumerate(STATUSES, start=1):
        print(f"{i}. {st}")
    choice = input("Enter choice: ").strip()

    try:
        idx = int(choice) - 1
        if idx < 0 or idx >= len(STATUSES):
            raise ValueError
        new_status = STATUSES[idx]
    except ValueError:
        print("Invalid status choice.\n")
        return

    match["status"] = new_status
    match["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    save_complaints(complaints)
    print("Complaint status updated successfully.\n")


def delete_complaint():
    complaints = load_complaints()
    if not complaints:
        print("\nNo complaints available to delete.\n")
        return

    complaint_id = input("\nEnter Complaint ID to delete: ").strip()
    new_list = [c for c in complaints if c["id"] != complaint_id]

    if len(new_list) == len(complaints):
        print("Complaint not found.\n")
        return

    confirm = input("Are you sure you want to delete this complaint? (y/n): ").strip().lower()
    if confirm != "y":
        print("Delete cancelled.\n")
        return

    save_complaints(new_list)
    print("Complaint deleted successfully.\n")


def show_reports():
    complaints = load_complaints()
    if not complaints:
        print("\nNo complaints to analyze.\n")
        return

    total = len(complaints)
    by_status = {}
    by_category = {}

    for c in complaints:
        by_status[c["status"]] = by_status.get(c["status"], 0) + 1
        by_category[c["category"]] = by_category.get(c["category"], 0) + 1

    print("\n===== REPORTS & ANALYTICS =====")
    print(f"Total complaints: {total}")

    print("\nBy Status:")
    for st in STATUSES:
        print(f"  {st}: {by_status.get(st, 0)}")

    print("\nBy Category:")
    for cat, count in by_category.items():
        print(f"  {cat}: {count}")

    # High priority open complaints
    high_open = [
        c for c in complaints
        if c["priority"] == "High" and c["status"] in ("OPEN", "IN_PROGRESS")
    ]
    print(f"\nHigh Priority Pending Complaints: {len(high_open)}\n")


def main_menu():
    init_storage()
    while True:
        print("===== CAMPUS COMPLAINT MANAGEMENT SYSTEM =====")
        print("1. Register New Complaint")
        print("2. View All Complaints")
        print("3. View Complaints by Status")
        print("4. View Complaints by Category")
        print("5. Update Complaint Status")
        print("6. Delete Complaint")
        print("7. Reports & Analytics")
        print("8. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_complaint()
        elif choice == "2":
            list_complaints()
        elif choice == "3":
            print("\nChoose Status:")
            for i, st in enumerate(STATUSES, start=1):
                print(f"{i}. {st}")
            c = input("Enter choice: ").strip()
            try:
                idx = int(c) - 1
                if 0 <= idx < len(STATUSES):
                    list_complaints(filter_by="status", filter_value=STATUSES[idx])
                else:
                    print("Invalid status.\n")
            except ValueError:
                print("Invalid status.\n")
        elif choice == "4":
            cat = choose_from_menu(CATEGORIES, "\nSelect Category to view:")
            list_complaints(filter_by="category", filter_value=cat)
        elif choice == "5":
            update_complaint_status()
        elif choice == "6":
            delete_complaint()
        elif choice == "7":
            show_reports()
        elif choice == "8":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main_menu()
