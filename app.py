from flask import Flask, render_template, request, redirect
from flask_login import LoginManager, login_user, logout_user, login_required
from models import db, User, Attendance
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import date


app = Flask(__name__)
app.secret_key = "attendance_secret"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///attendance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = '/'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ---------- Login ----------
@app.route('/', methods=['GET', 'POST'])
def login():
    message = None
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and check_password_hash(user.password, request.form['password']):
            login_user(user)
            return redirect('/dashboard')
        else:
            message = "Invalid username or password!"  # Highlight error
    return render_template('login.html', message=message)

# ---------- Register ----------
@app.route('/register', methods=['GET','POST'])
def register():
    message = None
    if request.method == 'POST':
        if User.query.filter_by(username=request.form['username']).first():
            message = "Username already exists!"
        else:
            # Fixed hashing method
            hashed_pw = generate_password_hash(request.form['password'], method='pbkdf2:sha256')
            user = User(username=request.form['username'], password=hashed_pw, role=request.form['role'])
            db.session.add(user)
            db.session.commit()
            return redirect('/dashboard')

    return render_template('register.html', message=message)

# ---------- Forgot Password ----------
@app.route('/forgot-password', methods=['GET','POST'])
def forgot_password():
    message = None
    username = ''
    show_new_password = False

    if request.method == 'POST':
        username = request.form['username']
        user = User.query.filter_by(username=username).first()
        action = request.form['action']

        if action == 'retrieve':
            if user:
                message = "User found. Enter new password below."
                show_new_password = True
            else:
                message = "Username not found!"
        elif action == 'change':
            if user:
                new_password = request.form['new_password']
                hashed_pw = generate_password_hash(new_password, method='pbkdf2:sha256')
                user.password = hashed_pw
                db.session.commit()
                message = "Password changed successfully!"
                show_new_password = False
            else:
                message = "Username not found!"
    
    return render_template('forgot_password.html', message=message, username=username, show_new_password=show_new_password)
#------------Attendance----------
@app.route('/attendance', methods=['GET','POST'])
@login_required
def attendance_entry():
    message = None

    if request.method == 'POST':
        emp_code = request.form['emp_code']
        date = request.form['date']
        check_in = request.form.get('check_in')
        check_out = request.form.get('check_out')
        reason = request.form.get('reason')

        # AUTO ABSENT LOGIC
        if not check_in and not check_out:
            status = 'Absent'
        else:
            status = request.form['status']

        att = Attendance(
        emp_code=emp_code,
        date=date,
        check_in=check_in,
        check_out=check_out,
        status=status,
        reason=reason
)
        db.session.add(att)
        db.session.commit()
        message = "Attendance saved successfully"
        status = request.form['status']
        reason = request.form.get('reason')

        if status == 'Leave' and not reason:
            message = "Leave reason is required"
        return render_template('attendance.html', message=message)
    return render_template(
    'attendance.html',
    message=message,
    date=date.today().isoformat()  # <-- this sets the default date to today
)

# ---------- Dashboard ----------
@app.route('/dashboard')
@login_required
def dashboard():
    total_days = Attendance.query.count()
    present = Attendance.query.filter_by(status='Present').count()
    absent = Attendance.query.filter_by(status='Absent').count()
    no_work = Attendance.query.filter_by(status='Present-No Work').count()

    return render_template(
        'dashboard.html',
        total_days=total_days,
        present=present,
        absent=absent,
        no_work=no_work
    )

# ---------- Logout ----------
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/dashboard')


# ---------- App Start ----------
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)




