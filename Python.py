
import csv
import json
import os

CSV_FILE = "students.csv"
JSON_FILE = "students.json"

# Choose storage format
def choose_format():
    print("\nChoose Storage Format")
    print("1. CSV")
    print("2. JSON")

    choice = input("Enter choice: ").strip()

    if choice == "1":
        return CSV_FILE
    elif choice == "2":
        return JSON_FILE
    else:
        print("Invalid choice. Using CSV.")
        return CSV_FILE


# Read student records
def load_students(filename):
    try:
        if not os.path.exists(filename):
            return []

        if filename.endswith(".csv"):
            with open(filename, "r", newline="") as file:
                return list(csv.DictReader(file))

        with open(filename, "r") as file:
            return json.load(file)

    except (OSError, json.JSONDecodeError, csv.Error) as error:
        print("Error reading file:", error)
        return []


# Save student records
def save_students(filename, students):
    try:
        if filename.endswith(".csv"):
            with open(filename, "w", newline="") as file:
                fields = ["id", "name", "age", "department", "marks"]
                writer = csv.DictWriter(file, fieldnames=fields)
                writer.writeheader()
                writer.writerows(students)

        else:
            with open(filename, "w") as file:
                json.dump(students, file, indent=4)

        return True

    except (OSError, csv.Error, TypeError) as error:
        print("Error saving file:", error)
        return False


# Add student
def add_student(filename):
    students = load_students(filename)

    try:
        student_id = input("Enter Student ID: ").strip()

        if any(s["id"] == student_id for s in students):
            print("Student ID already exists!")
            return

        name = input("Enter Student Name: ").strip()
        age = int(input("Enter Age: "))

        if age <= 0:
            raise ValueError("Age must be positive")

        department = input("Enter Department: ").strip()
        marks = float(input("Enter Marks: "))

        if not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100")

        student = {
            "id": student_id,
            "name": name,
            "age": age,
            "department": department,
            "marks": marks
        }

        students.append(student)

        if save_students(filename, students):
            print("Student added successfully!")

    except ValueError as error:
        print("Invalid input:", error)


# View students
def view_students(filename):
    students = load_students(filename)

    if not students:
        print("No student records found.")
        return

    print("\n----- STUDENT RECORDS -----")

    for student in students:
        print(student)


# Search student
def search_student(filename):
    students = load_students(filename)

    student_id = input("Enter Student ID to search: ").strip()

    result = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if result:
        print("Student Found:", result)
    else:
        print("Student not found.")


# Update student
def update_student(filename):
    students = load_students(filename)

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:
            try:
                student["name"] = input("Enter new name: ").strip()

                age = int(input("Enter new age: "))
                if age <= 0:
                    raise ValueError("Age must be positive")

                marks = float(input("Enter new marks: "))
                if not 0 <= marks <= 100:
                    raise ValueError("Marks must be between 0 and 100")

                student["age"] = age
                student["marks"] = marks
                student["department"] = input(
                    "Enter new department: "
                ).strip()

                if save_students(filename, students):
                    print("Student updated successfully!")

                return

            except ValueError as error:
                print("Invalid input:", error)
                return

    print("Student not found.")


# Delete student
def delete_student(filename):
    students = load_students(filename)

    student_id = input("Enter Student ID to delete: ").strip()

    updated_students = [
        s for s in students if s["id"] != student_id
    ]

    if len(updated_students) == len(students):
        print("Student not found.")
        return

    if save_students(filename, updated_students):
        print("Student deleted successfully!")


# Display students sorted by marks
def sort_students(filename):
    students = load_students(filename)

    sorted_students = sorted(
        students,
        key=lambda student: float(student["marks"]),
        reverse=True
    )

    print("\nStudents sorted by marks:")

    for student in sorted_students:
        print(student)


# Main menu
def main():
    filename = choose_format()

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Sort by Marks")
        print("7. Exit")

        try:
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                add_student(filename)

            elif choice == "2":
                view_students(filename)

            elif choice == "3":
                search_student(filename)

            elif choice == "4":
                update_student(filename)

            elif choice == "5":
                delete_student(filename)

            elif choice == "6":
                sort_students(filename)

            elif choice == "7":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice. Try again.")

        except (KeyboardInterrupt, EOFError):
            print("\nProgram stopped.")
            break


if __name__ == "__main__":
    main()
