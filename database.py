import sqlite3

DB_NAME = "teacher_management.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Dictionary'n akka deebi'uuf
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Teachers Table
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
    
    # Attendance Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            AttendanceID INTEGER PRIMARY KEY AUTOINCREMENT,
            TeacherID INTEGER,
            Date TEXT,
            Status TEXT,
            FOREIGN KEY (TeacherID) REFERENCES teachers(TeacherID)
        )
    """)

    # Leave Request Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leave_request (
            LeaveID INTEGER PRIMARY KEY AUTOINCREMENT,
            TeacherID INTEGER,
            StartDate TEXT,
            EndDate TEXT,
            Reason TEXT,
            Status TEXT DEFAULT 'Pending',
            FOREIGN KEY (TeacherID) REFERENCES teachers(TeacherID)
        )
    """)

    # Subject Assignment Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subject_assignment (
            AssignmentID INTEGER PRIMARY KEY AUTOINCREMENT,
            TeacherID INTEGER,
            Subject TEXT,
            Class TEXT,
            FOREIGN KEY (TeacherID) REFERENCES teachers(TeacherID)
        )
    """)

    # Payroll Table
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
