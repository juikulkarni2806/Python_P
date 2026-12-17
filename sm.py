
students = []

# Add Student
def add_student():
    roll = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")
    grade = input("Enter Grade: ")
    fees = float(input("Enter Fees: "))

    student = {
        "Roll": roll,
        "Name": name,
        "Grade": grade,
        "Fees": fees
    }

    students.append(student)
    print("Student Added Successfully!")


# Display Students
def display_students():
    if len(students) == 0:
        print("No Students Found!")
    else:
        for s in students:
            print(s)


# Search Student
def search_student():
    roll = int(input("Enter Roll Number: "))

    for s in students:
        if s["Roll"] == roll:
            print(s)
            return

    print("Student Not Found!")


# Update Student
def update_student():
    roll = int(input("Enter Roll Number: "))

    for s in students:
        if s["Roll"] == roll:
            s["Grade"] = input("Enter New Grade: ")
            print("Student Updated!")
            return

    print("Student Not Found!")


# Delete Student
def delete_student():
    roll = int(input("Enter Roll Number: "))

    for s in students:
        if s["Roll"] == roll:
            students.remove(s)
            print("Student Deleted!")
            return

    print("Student Not Found!")


# Count Students
def count_students():
    print("Total Students:", len(students))


# Main Program
while True:

    print("\n--- STUDENT MANAGEMENT SYSTEM ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Count Students")
    print("7. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        display_students()

    elif choice == 3:
        search_student()

    elif choice == 4:
        update_student()

    elif choice == 5:
        delete_student()

    elif choice == 6:
        count_students()

    elif choice == 7:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
