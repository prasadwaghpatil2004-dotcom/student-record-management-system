import csv
import os

# Configuration
DATA_FILE = "student_records.csv"
FIELDS = ["Roll Number", "Name", "Age", "Marks", "Subjects"]

def load_data():
    """Loads student records from the CSV file into a dictionary."""
    students = {}
    if not os.path.exists(DATA_FILE):
        return students
    
    with open(DATA_FILE, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            students[row["Roll Number"]] = {
                "Name": row["Name"],
                "Age": int(row["Age"]),
                "Marks": float(row["Marks"]),
                "Subjects": row["Subjects"]
            }
    return students

def save_data(students):
    """Saves the current student records back to the CSV file."""
    with open(DATA_FILE, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for roll_no, info in students.items():
            writer.writerow({
                "Roll Number": roll_no,
                "Name": info["Name"],
                "Age": info["Age"],
                "Marks": info["Marks"],
                "Subjects": info["Subjects"]
            })

def create_student(students):
    """Adds a new student record."""
    print("\n--- Add New Student ---")
    roll_no = input("Enter Roll Number (Unique ID): ").strip()
    
    if roll_no in students:
        print("❌ Error: A student with this Roll Number already exists!")
        return

    name = input("Enter Name: ").strip()
    
    try:
        age = int(input("Enter Age: "))
        marks = float(input("Enter Marks: "))
    except ValueError:
        print("❌ Invalid input. Age must be an integer and Marks must be a number.")
        return

    subjects = input("Enter Subjects (comma-separated): ").strip()

    # Store in dictionary
    students[roll_no] = {
        "Name": name,
        "Age": age,
        "Marks": marks,
        "Subjects": subjects
    }
    save_data(students)
    print(f"✅ Student '{name}' added successfully!")

def view_students(students):
    """Displays all student records."""
    print("\n--- Student Records ---")
    if not students:
        print("No records found.")
        return

    print(f"{'Roll No':<10} | {'Name':<20} | {'Age':<5} | {'Marks':<6} | {'Subjects'}")
    print("-" * 70)
    for roll_no, info in students.items():
        print(f"{roll_no:<10} | {info['Name']:<20} | {info['Age']:<5} | {info['Marks']:<6} | {info['Subjects']}")

def update_student(students):
    """Updates an existing student record."""
    print("\n--- Update Student Record ---")
    roll_no = input("Enter Roll Number to update: ").strip()

    if roll_no not in students:
        print("❌ Error: Student record not found.")
        return

    print("Leave field blank to keep current value.")
    current = students[roll_no]

    new_name = input(f"New Name [{current['Name']}]: ").strip() or current['Name']
    
    new_age_raw = input(f"New Age [{current['Age']}]: ").strip()
    new_age = int(new_age_raw) if new_age_raw else current['Age']
    
    new_marks_raw = input(f"New Marks [{current['Marks']}]: ").strip()
    new_marks = float(new_marks_raw) if new_marks_raw else current['Marks']
    
    new_subjects = input(f"New Subjects [{current['Subjects']}]: ").strip() or current['Subjects']

    # Update dictionary
    students[roll_no] = {
        "Name": new_name,
        "Age": new_age,
        "Marks": new_marks,
        "Subjects": new_subjects
    }
    save_data(students)
    print("✅ Record updated successfully!")

def delete_student(students):
    """Deletes a student record."""
    print("\n--- Delete Student Record ---")
    roll_no = input("Enter Roll Number to delete: ").strip()

    if roll_no in students:
        del students[roll_no]
        save_data(students)
        print(f"✅ Student record {roll_no} deleted successfully.")
    else:
        print("❌ Error: Student record not found.")

def main():
    """Main CLI Menu Loop."""
    students = load_data()
    
    while True:
        print("\n======================================")
        print(" STUDENT RECORD MANAGEMENT SYSTEM (CLI) ")
        print("======================================")
        print("1. Add Student Record (Create)")
        print("2. View All Student Records (Read)")
        print("3. Update Student Record (Update)")
        print("4. Delete Student Record (Delete)")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == '1':
            create_student(students)
        elif choice == '2':
            view_students(students)
        elif choice == '3':
            update_student(students)
        elif choice == '4':
            delete_student(students)
        elif choice == '5':
            print("Exiting application. Goodbye!")
            break
        else:
            print("❌ Invalid selection. Please choose a number between 1 and 5.")

if __name__ == "__main__":
    main()