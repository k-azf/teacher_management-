#this is data base
import sqlite3

def init_db():
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()

    # Teachers table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS teachers (
            TeacherID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Gender TEXT,
            Phone TEXT,
            Email TEXT,
            Qualification TEXT,
            Address TEXT,
            SalaryRate REAL
        )
    """)

    # Attendance table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            AttendanceID INTEGER PRIMARY KEY AUTOINCREMENT,
            TeacherID INTEGER,
            Date TEXT,
            Status TEXT,
            FOREIGN KEY (TeacherID) REFERENCES teachers(TeacherID)
        )
    """)

    # Leave Request table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leave_request (
            LeaveID INTEGER PRIMARY KEY AUTOINCREMENT,
            TeacherID INTEGER,
            StartDate TEXT,
            EndDate TEXT,
            Reason TEXT,
            Status TEXT,
            FOREIGN KEY (TeacherID) REFERENCES teachers(TeacherID)
        )
    """)

    # Subject Assignment table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subject_assignment (
            AssignmentID INTEGER PRIMARY KEY AUTOINCREMENT,
            TeacherID INTEGER,
            Subject TEXT,
            Class TEXT,
            FOREIGN KEY (TeacherID) REFERENCES teachers(TeacherID)
        )
    """)

    # Payroll table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payroll (
            PayrollID INTEGER PRIMARY KEY AUTOINCREMENT,
            TeacherID INTEGER,
            Month TEXT,
            TotalWorkingDays INTEGER,
            DaysPresent INTEGER,
            SalaryRate REAL,
            TotalAmount REAL,
            PaymentDate TEXT,
            FOREIGN KEY (TeacherID) REFERENCES teachers(TeacherID)
        )
    """)

    conn.commit()
    conn.close()
