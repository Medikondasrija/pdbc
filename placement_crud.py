import mysql.connector

# ------------------ DATABASE CONNECTION ------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234567890",   # change if needed
        database="placement"
    )

# ------------------ CREATE ------------------
def add_student():
    conn = get_connection()
    cursor = conn.cursor()

    student_id = int(input("Enter Student ID: "))
    name = input("Enter Name: ")
    department = input("Enter Department: ")
    cgpa = float(input("Enter CGPA: "))

    query = "INSERT INTO students VALUES (%s, %s, %s, %s)"
    values = (student_id, name, department, cgpa)

    cursor.execute(query, values)
    conn.commit()

    print("✅ Student Added Successfully!")
    conn.close()

# ------------------ READ ------------------
def view_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    print("\n--- Student Records ---")
    for row in records:
        print(row)

    conn.close()

# ------------------ UPDATE ------------------
def update_student():
    conn = get_connection()
    cursor = conn.cursor()

    student_id = int(input("Enter Student ID to Update: "))
    new_cgpa = float(input("Enter New CGPA: "))

    query = "UPDATE students SET cgpa = %s WHERE student_id = %s"
    cursor.execute(query, (new_cgpa, student_id))
    conn.commit()

    print("✅ Student Updated Successfully!")
    conn.close()

# ------------------ DELETE ------------------
def delete_student():
    conn = get_connection()
    cursor = conn.cursor()

    student_id = int(input("Enter Student ID to Delete: "))

    query = "DELETE FROM students WHERE student_id = %s"
    cursor.execute(query, (student_id,))
    conn.commit()

    print("✅ Student Deleted Successfully!")
    conn.close()
#-----------------department-----------------
def show_departments():
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT DISTINCT department FROM students"
    cursor.execute(query)

    records = cursor.fetchall()

    print("\n--- Departments ---")
    for dept in records:
        print(dept[0])

    conn.close()

# ------------------ MAIN MENU ------------------
def main():
    while True:
        print("\n===== Student Placement Management =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5.view department")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            show_departments()
        elif choice == "6":
            print("Exiting Program...")
            break
        else:
            print("Invalid Choice!")

if __name__ == "__main__":
    main()
