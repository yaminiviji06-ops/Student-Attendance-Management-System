import csv
import os
from datetime import datetime

STUDENT_FILE = "students.csv"
ATTENDANCE_FILE = "attendance.csv"

def initialize_files():
    if not os.path.exists(STUDENT_FILE):
        with open(STUDENT_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["RFID", "Name"])

    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["RFID", "Name", "Date", "Time", "Status"])

def register_student():
    rfid = input("Enter RFID: ")
    name = input("Enter Student Name: ")

    with open(STUDENT_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([rfid, name])

    print("Student Registered Successfully!")

def get_student(rfid):
    with open(STUDENT_FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            if row[0] == rfid:
                return row[1]

    return None

def attendance_already_marked(rfid, today):
    with open(ATTENDANCE_FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            if row[0] == rfid and row[2] == today:
                return True

    return False

def mark_attendance():
    rfid = input("Scan RFID: ")

    name = get_student(rfid)

    if not name:
        print("Student Not Found!")
        return

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    if attendance_already_marked(rfid, date):
        print("Attendance Already Marked Today!")
        return

    with open(ATTENDANCE_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([rfid, name, date, time, "Present"])

    print(f"Attendance Marked for {name}")

def view_students():
    print("\n--- Registered Students ---")

    with open(STUDENT_FILE, "r") as f:
        reader = csv.reader(f)

        for row in reader:
            print(row)

def view_attendance():
    print("\n--- Attendance Report ---")

    with open(ATTENDANCE_FILE, "r") as f:
        reader = csv.reader(f)

        for row in reader:
            print(row)

initialize_files()

while True:
    print("\n===== SMART RFID ATTENDANCE SYSTEM =====")
    print("1. Register Student")
    print("2. Mark Attendance")
    print("3. View Students")
    print("4. View Attendance Report")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        register_student()

    elif choice == "2":
        mark_attendance()

    elif choice == "3":
        view_students()

    elif choice == "4":
        view_attendance()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
