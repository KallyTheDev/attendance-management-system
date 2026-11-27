import os, io
from datetime import date, datetime
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from openpyxl import Workbook

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'change-this-secret-before-deployment')
db_url = os.getenv('DATABASE_URL', 'sqlite:///attendance.db')
if db_url.startswith('postgres://'): db_url = db_url.replace('postgres://', 'postgresql://', 1)
app.config['SQLALCHEMY_DATABASE_URI'] = db_url
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    roll_no = db.Column(db.String(50), unique=True, nullable=False)
    department = db.Column(db.String(100))
    email = db.Column(db.String(100))
    phone = db.Column(db.String(20))

class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    student_name = db.Column(db.String(100), nullable=False)
    attendance_date = db.Column(db.Date, nullable=False, default=date.today)
    status = db.Column(db.String(20), nullable=False)
    student = db.relationship('Student')
    __table_args__ = (db.UniqueConstraint('student_id', 'attendance_date', name='unique_student_day'),)

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if 'admin_id' not in session: return redirect(url_for('login'))
        return fn(*args, **kwargs)
    return wrapper

@app.context_processor
def inject_today(): return {'today': date.today()}

@app.route('/')
def home(): return redirect(url_for('dashboard') if 'admin_id' in session else url_for('login'))

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        admin = Admin.query.filter_by(username=request.form.get('username','').strip()).first()
        password = request.form.get('password','')
        valid = admin and (check_password_hash(admin.password_hash, password) or admin.password_hash == password)
        if valid:
            # Upgrade legacy plain-text passwords after a successful login.
            if admin.password_hash == password: admin.password_hash = generate_password_hash(password); db.session.commit()
            session.clear(); session['admin_id'] = admin.id; session['admin_name'] = admin.username
            return redirect(url_for('dashboard'))
        flash('Invalid username or password.', 'error')
    return render_template('login.html')

@app.route('/logout')
def logout(): session.clear(); return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    total = Student.query.count(); present = Attendance.query.filter_by(attendance_date=date.today(), status='Present').count(); absent = Attendance.query.filter_by(attendance_date=date.today(), status='Absent').count()
    recent = Attendance.query.order_by(Attendance.attendance_date.desc(), Attendance.id.desc()).limit(7).all()
    return render_template('dashboard.html', total=total, present=present, absent=absent, records=recent)

@app.route('/students', methods=['GET','POST'])
@login_required
def students():
    if request.method == 'POST':
        sid=request.form.get('student_id'); name=request.form.get('name','').strip(); roll=request.form.get('roll_no','').strip()
        if not name or not roll: flash('Student name and roll number are required.', 'error')
        elif Student.query.filter(Student.roll_no==roll, Student.id != (int(sid) if sid else -1)).first(): flash('That roll number already exists.', 'error')
        else:
            s=Student.query.get(int(sid)) if sid else Student()
            if not s: flash('Student not found.', 'error')
            else:
                s.name=name; s.roll_no=roll; s.department=request.form.get('department','').strip(); s.email=request.form.get('email','').strip(); s.phone=request.form.get('phone','').strip()
                if not sid: db.session.add(s)
                db.session.commit(); flash('Student saved successfully.', 'success')
        return redirect(url_for('students'))
    q=request.args.get('q','').strip()
    query=Student.query
    if q: query=query.filter(db.or_(Student.name.ilike(f'%{q}%'),Student.roll_no.ilike(f'%{q}%'),Student.department.ilike(f'%{q}%')))
    edit=Student.query.get(request.args.get('edit',type=int)) if request.args.get('edit') else None
    return render_template('students.html', students=query.order_by(Student.name).all(), q=q, edit=edit)

@app.post('/students/<int:sid>/delete')
@login_required
def delete_student(sid):
    s=Student.query.get_or_404(sid); Attendance.query.filter_by(student_id=s.id).delete(); db.session.delete(s); db.session.commit(); flash('Student and related attendance records deleted.', 'success'); return redirect(url_for('students'))

@app.route('/attendance', methods=['GET','POST'])
@login_required
def attendance():
    selected_date=request.values.get('attendance_date') or date.today().isoformat()
    try: chosen=date.fromisoformat(selected_date)
    except ValueError: chosen=date.today(); selected_date=chosen.isoformat()
    if request.method=='POST':
        ids=request.form.getlist('student_id'); statuses=request.form
        for sid in ids:
            student=Student.query.get(int(sid)); status=statuses.get(f'status_{sid}')
            if student and status in ('Present','Absent'):
                record=Attendance.query.filter_by(student_id=student.id,attendance_date=chosen).first()
                if record: record.status=status; record.student_name=student.name
                else: db.session.add(Attendance(student_id=student.id,student_name=student.name,attendance_date=chosen,status=status))
        db.session.commit(); flash('Attendance saved.', 'success'); return redirect(url_for('attendance',attendance_date=selected_date))
    all_students=Student.query.order_by(Student.name).all(); existing={a.student_id:a.status for a in Attendance.query.filter_by(attendance_date=chosen).all()}
    return render_template('attendance.html', students=all_students, existing=existing, selected_date=selected_date)

@app.route('/records')
@login_required
def records():
    q=request.args.get('q','').strip(); chosen=request.args.get('attendance_date','').strip(); status=request.args.get('status','').strip()
    query=Attendance.query
    if q: query=query.filter(Attendance.student_name.ilike(f'%{q}%'))
    if chosen:
        try: query=query.filter(Attendance.attendance_date==date.fromisoformat(chosen))
        except ValueError: pass
    if status in ('Present','Absent'): query=query.filter_by(status=status)
    rows=query.order_by(Attendance.attendance_date.desc(),Attendance.student_name).all()
    return render_template('records.html', records=rows, q=q, selected_date=chosen, selected_status=status)

@app.route('/reports')
@login_required
def reports():
    total=Student.query.count(); count=Attendance.query.count(); present=Attendance.query.filter_by(status='Present').count(); absent=Attendance.query.filter_by(status='Absent').count()
    days=db.session.query(Attendance.attendance_date, db.func.count(Attendance.id)).group_by(Attendance.attendance_date).order_by(Attendance.attendance_date.desc()).limit(10).all()
    return render_template('reports.html', total=total, count=count, present=present, absent=absent, days=days)

@app.route('/export')
@login_required
def export():
    workbook=Workbook(); sheet=workbook.active; sheet.title='Attendance Report'
    sheet.append(['Date','Student Name','Status'])
    for r in Attendance.query.order_by(Attendance.attendance_date.desc(),Attendance.student_name).all():
        sheet.append([r.attendance_date.isoformat(),r.student_name,r.status])
    output=io.BytesIO(); workbook.save(output); output.seek(0)
    return send_file(output,mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',as_attachment=True,download_name='attendance_report.xlsx')

with app.app_context():
    db.create_all()
    if not Admin.query.filter_by(username=os.getenv('ADMIN_USERNAME','admin')).first():
        db.session.add(Admin(username=os.getenv('ADMIN_USERNAME','admin'), password_hash=generate_password_hash(os.getenv('ADMIN_PASSWORD','admin123')))); db.session.commit()

    # Keep the two demonstration records supplied with the original project on first setup.
    if Student.query.count() == 0:
        s1=Student(name='test 1',roll_no='test1',department='test1',email='test1@gmail.com',phone='08112345678')
        s2=Student(name='test 2',roll_no='test2',department='test2',email='test2@gmail.com',phone='07012345678')
        db.session.add_all([s1,s2]); db.session.flush()
        db.session.add_all([
            Attendance(student_id=s1.id,student_name=s1.name,attendance_date=date(2026,10,2),status='Present'),
            Attendance(student_id=s2.id,student_name=s2.name,attendance_date=date(2026,10,2),status='Absent')
        ])
        db.session.commit()

if __name__ == '__main__': app.run(host='0.0.0.0', port=int(os.getenv('PORT',5000)), debug=False)
