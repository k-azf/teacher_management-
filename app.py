from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import sqlite3
from database import get_db_connection, init_db

app = Flask(__name__)
app.secret_key = "teacher_management_secret_key"

init_db()

# ---------------- LOGIN & LOGOUT ----------------
@app.route('/login', methods=['POST'])
def login():
    role = request.form.get('role', '').lower() # Convert input role to lowercase
    user_id = request.form.get('user_id')
    password = request.form.get('password')

    # Check for administrator role
    if role in ['admin', 'administrator']:
        if user_id == 'admin' and password == 'admin123':
            session['user_type'] = 'admin'
            session['username'] = 'Administrator'
            return redirect(url_for('admin_dashboard'))
        else:
            return render_template('login.html', error="Invalid Admin Credentials!")
    else:
        # Teacher login logic
        conn = get_db_connection()
        teacher = conn.execute("SELECT * FROM teachers WHERE TeacherID=?", (user_id,)).fetchone()
        conn.close()

        if teacher:
            session['user_type'] = 'teacher'
            session['teacher_id'] = teacher['TeacherID']
            session['username'] = teacher['Name']
            return redirect(url_for('teacher_dashboard'))
        else:
            return render_template('login.html', error="Teacher ID not found!")
 
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

# ---------------- ADMIN DASHBOARD ----------------
@app.route('/admin')
def admin_dashboard():
    if session.get('user_type') != 'admin':
        return redirect(url_for('index'))
    
    conn = get_db_connection()
    teachers = conn.execute("SELECT * FROM teachers").fetchall()
    leaves = conn.execute("""
        SELECT l.*, t.Name FROM leave_request l 
        JOIN teachers t ON l.TeacherID = t.TeacherID
    """).fetchall()
    assignments = conn.execute("""
        SELECT s.*, t.Name FROM subject_assignment s 
        JOIN teachers t ON s.TeacherID = t.TeacherID
    """).fetchall()
    conn.close()

    return render_template('admin_dashboard.html', teachers=teachers, leaves=leaves, assignments=assignments)

# Teacher Add (API)
@app.route('/api/add_teacher', methods=['POST'])
def add_teacher():
    if session.get('user_type') != 'admin':
        return jsonify({'success': False}), 403
    
    data = request.form
    conn = get_db_connection()
    conn.execute("""
        INSERT INTO teachers (Name, Gender, Phone, Email, Qualification, Address, SalaryRate)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (data['name'], data['gender'], data['phone'], data['email'], data['qualification'], data['address'], data['salary_rate']))
    conn.commit()
    conn.close()
    return redirect(url_for('admin_dashboard'))

# Leave Action (Approve/Reject)
@app.route('/api/leave_status/<int:leave_id>/<string:status>')
def leave_status(leave_id, status):
    if session.get('user_type') != 'admin':
        return jsonify({'success': False}), 403

    conn = get_db_connection()
    conn.execute("UPDATE leave_request SET Status=? WHERE LeaveID=?", (status, leave_id))
    conn.commit()
    conn.close()
    return redirect(url_for('admin_dashboard'))

# ---------------- TEACHER DASHBOARD ----------------
@app.route('/teacher')
def teacher_dashboard():
    if session.get('user_type') != 'teacher':
        return redirect(url_for('index'))
    
    t_id = session['teacher_id']
    conn = get_db_connection()
    teacher = conn.execute("SELECT * FROM teachers WHERE TeacherID=?", (t_id,)).fetchone()
    subjects = conn.execute("SELECT * FROM subject_assignment WHERE TeacherID=?", (t_id,)).fetchall()
    leaves = conn.execute("SELECT * FROM leave_request WHERE TeacherID=?", (t_id,)).fetchall()
    attendance = conn.execute("SELECT * FROM attendance WHERE TeacherID=?", (t_id,)).fetchall()
    conn.close()

    return render_template('teacher_dashboard.html', teacher=teacher, subjects=subjects, leaves=leaves, attendance=attendance)

# Teacher Submit Leave
@app.route('/api/submit_leave', methods=['POST'])
def submit_leave():
    if session.get('user_type') != 'teacher':
        return jsonify({'success': False}), 403

    t_id = session['teacher_id']
    data = request.form
    conn = get_db_connection()
    conn.execute("""
        INSERT INTO leave_request (TeacherID, StartDate, EndDate, Reason, Status)
        VALUES (?, ?, ?, ?, 'Pending')
    """, (t_id, data['start_date'], data['end_date'], data['reason']))
    conn.commit()
    conn.close()
    return redirect(url_for('teacher_dashboard'))

if __name__ == '__main__':
    app.run(debug=True)