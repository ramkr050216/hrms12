import os
from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Employee, Attendance

app = Flask(__name__)
# Secret key for flash messages and sessions
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key-12345")

# FIX: Vercel/Heroku provide 'postgres://', but SQLAlchemy 1.4+ requires 'postgresql://'
uri = os.getenv("DATABASE_URL")
if uri and uri.startswith("postgres://"):
    uri = uri.replace("postgres://", "postgresql://", 1)

# Default to SQLite for local development if no DATABASE_URL is provided
app.config['SQLALCHEMY_DATABASE_URI'] = uri or "sqlite:///hrms_local.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Initialize database tables within application context
with app.app_context():
    try:
        db.create_all()
    except Exception as e:
        print(f"Error creating database tables: {e}")

@app.route('/')
def index():
    try:
        emp_count = Employee.query.count()
        att_count = Attendance.query.count()
        return render_template('index.html', emp_count=emp_count, att_count=att_count)
    except Exception as e:
        return f"Database Connection Error: {str(e)}", 500

@app.route('/employees', methods=['GET', 'POST'])
def employees():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        dept = request.form.get('dept')
        
        if not name or not email:
            flash('Name and Email are required!', 'danger')
            return redirect(url_for('employees'))

        try:
            new_emp = Employee(name=name, email=email, department=dept)
            db.session.add(new_emp)
            db.session.commit()
            flash('Employee added successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding employee: {str(e)}', 'danger')
            
        return redirect(url_for('employees'))
    
    all_employees = Employee.query.order_by(Employee.id.desc()).all()
    return render_template('employees.html', employees=all_employees)

@app.route('/employees/delete/<int:id>')
def delete_employee(id):
    emp = Employee.query.get_or_404(id)
    try:
        db.session.delete(emp)
        db.session.commit()
        flash(f'Employee {emp.name} removed successfully.', 'info')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting employee: {str(e)}', 'danger')
    return redirect(url_for('employees'))

@app.route('/attendance', methods=['GET', 'POST'])
def attendance():
    if request.method == 'POST':
        emp_id = request.form.get('employee_id')
        status = request.form.get('status')
        
        if not emp_id or not status:
            flash('Please select an employee and status.', 'warning')
            return redirect(url_for('attendance'))

        try:
            new_att = Attendance(employee_id=emp_id, status=status)
            db.session.add(new_att)
            db.session.commit()
            flash('Attendance recorded!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error: {str(e)}', 'danger')
            
        return redirect(url_for('attendance'))
    
    # Efficiently query attendance with employee names
    history = db.session.query(Attendance, Employee).join(Employee, Attendance.employee_id == Employee.id).order_by(Attendance.date.desc()).all()
    employees = Employee.query.all()
    return render_template('attendance.html', history=history, employees=employees)

# Vercel requires the app object to be exposed
if __name__ == "__main__":
    app.run(debug=True)
