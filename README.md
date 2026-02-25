🎓 Student Placement Management System

A simple Python + MySQL CRUD application to manage student placement records.
This is a menu-driven console-based project that allows users to add, view, update, and delete student records from a MySQL database.

📌 Features

✅ Add new student

✅ View all students

✅ Update student CGPA

✅ Delete student record

✅ View unique departments

✅ Menu-driven interface

✅ MySQL database connectivity

✅ Uses parameterized queries (SQL injection safe)

🛠 Technologies Used

Python 3

MySQL

mysql-connector-python

🗂 Project Structure
student_placement/
│
├── main.py
├── README.md
🗄 Database Setup
Step 1: Create Database
CREATE DATABASE placement;
USE placement;
Step 2: Create Table
CREATE TABLE students (
    student_id INT PRIMARY KEY,
    name VARCHAR(50),
    department VARCHAR(50),
    cgpa FLOAT
);
📦 Installation
1️⃣ Install MySQL Connector
pip install mysql-connector-python
2️⃣ Update Database Credentials

Inside the Python file, update:

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="placement"
    )
▶️ How to Run
python main.py

You will see:

===== Student Placement Management =====
1. Add Student
2. View Students
3. Update Student
4. Delete Student
5. View Department
6. Exit

Enter the option number to perform operations.

🔄 CRUD Operations
Operation	Description
Create	Add new student record
Read	View all student records
Update	Update student CGPA
Delete	Remove student record
Distinct	View unique departments
📷 Sample Output
--- Student Records ---
ID: 101, Name: Prasad, Dept: CSE, CGPA: 8.5
ID: 102, Name: Ravi, Dept: ECE, CGPA: 7.9
🚀 Future Improvements

🔹 Add placement eligibility filter (CGPA > 7)

🔹 Add company table

🔹 Add placement status column

🔹 Add search by department

🔹 Add admin login system

🔹 Convert to GUI (Tkinter)

🔹 Convert to Web App (Flask)

🔹 Add report generation

🎯 Learning Outcomes

Understanding CRUD operations

Python-MySQL integration

Database connectivity

Menu-driven application development

SQL query execution using Python
