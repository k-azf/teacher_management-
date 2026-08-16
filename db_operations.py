import sqlite3

# TEACHER Operations
def add_teacher(name, gender, phone, email, qualification, address, salary_rate):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO teachers (Name, Gender, Phone, Email, Qualification, Address, SalaryRate)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, gender, phone, email, qualification, address, salary_rate))
    conn.commit()
    conn.close()

def update_teacher(teacher_id, name, gender, phone, email, qualification, address, salary_rate):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE teachers
        SET Name=?, Gender=?, Phone=?, Email=?, Qualification=?, Address=?, SalaryRate=?
        WHERE TeacherID=?
    """, (name, gender, phone, email, qualification, address, salary_rate, teacher_id))
    conn.commit()
    conn.close()

def delete_teacher(teacher_id):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM teachers WHERE TeacherID=?", (teacher_id,))
    conn.commit()
    conn.close()

def search_teacher(keyword):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT t.TeacherID, t.Name, t.Gender, t.Phone, t.Email, 
               t.Qualification, t.Address, t.SalaryRate, s.Subject, s.Class
        FROM teachers t
        LEFT JOIN subject_assignment s ON t.TeacherID = s.TeacherID
        WHERE t.Name LIKE ? OR t.Phone LIKE ? OR t.Email LIKE ? OR s.Subject LIKE ? OR s.Class LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"))
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_teacher_by_id(teacher_id):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM teachers WHERE TeacherID=?", (teacher_id,))
    row = cursor.fetchone()
    conn.close()
    return row

# Attendance Operations
def mark_attendance(teacher_id, date, status):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO attendance (TeacherID, Date, Status)
        VALUES (?, ?, ?)
    """, (teacher_id, date, status))
    conn.commit()
    conn.close()

def get_attendance_by_teacher(teacher_id):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM attendance WHERE TeacherID=?", (teacher_id,))
    rows = cursor.fetchall()
    conn.close()
    return rows

# Leave Request Operations
def submit_leave(teacher_id, start_date, end_date, reason, status="Pending"):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO leave_request (TeacherID, StartDate, EndDate, Reason, Status)
        VALUES (?, ?, ?, ?, ?)
    """, (teacher_id, start_date, end_date, reason, status))
    conn.commit()
    conn.close()

def approve_leave(leave_id, status):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE leave_request SET Status=? WHERE LeaveID=?", (status, leave_id))
    conn.commit()
    conn.close()

# Subject Assignment Operations
def assign_subject_class(teacher_id, subject, class_name):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO subject_assignment (TeacherID, Subject, Class)
        VALUES (?, ?, ?)
    """, (teacher_id, subject, class_name))
    conn.commit()
    conn.close()

def get_assigned_subjects(teacher_id):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM subject_assignment WHERE TeacherID=?", (teacher_id,))
    rows = cursor.fetchall()
    conn.close()
    return rows

# Payroll Operations
def calculate_salary(teacher_id, month, total_working_days, salary_rate):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM attendance
        WHERE TeacherID=? AND Status='Present' AND Date LIKE ?
    """, (teacher_id, f"{month}-%"))
    days_present = cursor.fetchone()[0]

    total_amount = (days_present / float(total_working_days)) * float(salary_rate) if int(total_working_days) > 0 else 0

    cursor.execute("""
        INSERT INTO payroll (TeacherID, Month, TotalWorkingDays, DaysPresent, SalaryRate, TotalAmount, PaymentDate)
        VALUES (?, ?, ?, ?, ?, ?, DATE('now'))
    """, (teacher_id, month, total_working_days, days_present, salary_rate, total_amount))

    conn.commit()
    conn.close()
    return total_amount

def get_payroll_by_teacher(teacher_id):
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM payroll WHERE TeacherID=?", (teacher_id,))
    rows = cursor.fetchall()
    conn.close()
    return rows

# Report Functions
def get_attendance_report():
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT a.AttendanceID, t.Name, a.Date, a.Status 
        FROM attendance a 
        JOIN teachers t ON a.TeacherID = t.TeacherID
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_payroll_report():
    conn = sqlite3.connect("teacher_management.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.PayrollID, t.Name, p.Month, p.DaysPresent, p.TotalWorkingDays, p.TotalAmount, p.PaymentDate
        FROM payroll p 
        JOIN teachers t ON p.TeacherID = t.TeacherID
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows