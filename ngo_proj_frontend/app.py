from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector
import bcrypt

app = Flask(__name__)
app.secret_key = 'cwit_secret_key'

# ── DATABASE ────────────────────────────────────────────────────
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="server",   # ← change this if your MySQL password is different
        database="flask_login"
    )

# ══════════════════════════════════════════════════════════════
#  PUBLIC ROUTES
# ══════════════════════════════════════════════════════════════

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/activities')
def activities():
    return render_template('activities.html')

@app.route('/events')
def events():
    return render_template('events.html')

@app.route('/thanks')
def thanks():
    return render_template('thanks.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

# ── ACTIVITY DETAIL PAGES ───────────────────────────────────────

@app.route('/study')
def study():
    return render_template('study.html')

@app.route('/special')
def special():
    return render_template('special.html')

@app.route('/remedial')
def remedial():
    return render_template('remedial.html')

@app.route('/nutrition')
def nutrition():
    return render_template('nutrition.html')

@app.route('/computer')
def computer():
    return render_template('computer.html')

@app.route('/football')
def football():
    return render_template('football.html')

@app.route('/yoga')
def yoga():
    return render_template('yoga.html')

@app.route('/sketching')
def sketching():
    return render_template('sketching.html')

@app.route('/chess')
def chess():
    return render_template('chess.html')

# ── DONATE ──────────────────────────────────────────────────────

@app.route('/donate', methods=['GET', 'POST'])
def donate():
    if request.method == 'POST':
        name          = request.form['name']
        email         = request.form['email']
        amount        = request.form['amount']
        donation_type = request.form['donation_type']

        db  = get_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO donations (name, email, amount, donation_type) VALUES (%s, %s, %s, %s)",
            (name, email, amount, donation_type)
        )
        db.commit()
        cur.close()
        db.close()
        return redirect(url_for('thanks'))

    return render_template('donate.html')

# ══════════════════════════════════════════════════════════════
#  USER AUTH ROUTES (Register / Login / Logout)
# ══════════════════════════════════════════════════════════════

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        first_name       = request.form.get('first_name', '').strip()
        last_name        = request.form.get('last_name', '').strip()
        username         = request.form.get('username', '').strip()
        email            = request.form.get('email', '').strip()
        password         = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()

        # Validations
        if len(username) < 3:
            return render_template('register.html', error='Username must be at least 3 characters.')
        if len(password) < 6:
            return render_template('register.html', error='Password must be at least 6 characters.')
        if password != confirm_password:
            return render_template('register.html', error='Passwords do not match.')

        db  = get_db()
        cur = db.cursor(dictionary=True)

        # Check duplicate username/email
        cur.execute("SELECT id FROM site_users WHERE username=%s OR email=%s", (username, email))
        if cur.fetchone():
            cur.close(); db.close()
            return render_template('register.html', error='Username or email already exists.')

        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        full_name = f"{first_name} {last_name}".strip()

        cur.execute(
            "INSERT INTO site_users (username, email, password, full_name) VALUES (%s,%s,%s,%s)",
            (username, email, hashed, full_name)
        )
        db.commit()
        cur.close()
        db.close()
        return render_template('register.html', success=f'Account created for "{username}"!')

    return render_template('register.html')


@app.route('/user-login', methods=['GET', 'POST'])
def user_login():
    next_url = request.args.get('next', '/feedback')
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        db  = get_db()
        cur = db.cursor(dictionary=True)
        cur.execute(
            "SELECT * FROM site_users WHERE username=%s OR email=%s", (username, username)
        )
        user = cur.fetchone()
        cur.close()
        db.close()

        if user:
            stored = user.get('password', '')
            stored_bytes = stored.encode('utf-8') if isinstance(stored, str) else stored
            if bcrypt.checkpw(password.encode('utf-8'), stored_bytes):
                session['user']    = user['username']
                session['user_id'] = user['id']
                session['user_name'] = user.get('full_name') or user['username']
                return redirect(next_url)
            else:
                return render_template('user_login.html', error='Incorrect password.')
        else:
            return render_template('user_login.html', error='User not found. Please register first.')

    return render_template('user_login.html')


@app.route('/user-logout')
def user_logout():
    session.pop('user', None)
    session.pop('user_id', None)
    session.pop('user_name', None)
    return redirect(url_for('feedback_page'))


# ── FEEDBACK (PUBLIC) ───────────────────────────────────────────

@app.route('/feedback', methods=['GET', 'POST'])
def feedback_page():
    db  = get_db()
    cur = db.cursor(dictionary=True)

    if request.method == 'POST':
        if not session.get('user'):
            return redirect(url_for('user_login', next='/feedback'))

        message  = request.form.get('message', '').strip()
        category = 'General'  # category removed from form
        rating   = int(request.form.get('rating', '0') or '0')  # safe int conversion
        name     = session.get('user_name') or session.get('user')
        email    = ''

        # Get user email
        user_id = session.get('user_id')
        if user_id:
            cur.execute("SELECT email FROM site_users WHERE id=%s", (user_id,))
            u = cur.fetchone()
            if u: email = u.get('email', '')

        cur.execute(
            "INSERT INTO feedback (name, email, message, category, rating, user_id) VALUES (%s,%s,%s,%s,%s,%s)",
            (name, email, message, category, rating, user_id)  # rating is always int
        )
        db.commit()

        # Fetch recent feedbacks for display
        cur.execute("SELECT * FROM feedback ORDER BY id DESC LIMIT 6")
        recent = cur.fetchall()
        cur.close()
        db.close()
        return render_template('user_feedback.html',
                               success='Thank you! Your feedback has been submitted.',
                               recent_feedbacks=recent)

    # GET: load recent feedbacks
    cur.execute("SELECT * FROM feedback ORDER BY id DESC LIMIT 6")
    recent = cur.fetchall()
    cur.close()
    db.close()
    return render_template('user_feedback.html', recent_feedbacks=recent)

# ══════════════════════════════════════════════════════════════
#  ADMIN ROUTES
# ══════════════════════════════════════════════════════════════

@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        db  = get_db()
        cur = db.cursor(dictionary=True)
        # Fetch by username only so we can debug password mismatches
        cur.execute("SELECT * FROM users WHERE username=%s", (username,))
        user = cur.fetchone()
        cur.close()
        db.close()

        if user:
            stored = user.get('password') or user.get('pass') or user.get('passwd') or ''
            stored_bytes = stored.encode('utf-8') if isinstance(stored, str) else stored
            password_bytes = password.encode('utf-8')

            # Check if bcrypt hash (starts with $2a$ or $2b$)
            if stored_bytes.startswith(b'$2') or str(stored).startswith('$2'):
                # bcrypt verification
                if bcrypt.checkpw(password_bytes, stored_bytes):
                    session['admin'] = username
                    return redirect(url_for('admin_dashboard'))
                else:
                    return render_template('admin-login.html',
                        error='Incorrect password. Please try again.')
            else:
                # plain text comparison fallback
                if str(stored).strip() == password:
                    session['admin'] = username
                    return redirect(url_for('admin_dashboard'))
                else:
                    return render_template('admin-login.html',
                        error='Incorrect password. Please try again.')
        else:
            return render_template('admin-login.html',
                error=f'Username "{username}" not found in database.')

    return render_template('admin-login.html')


# ── DEBUG ROUTE: visit /debug-users to see what is in your users table ──
@app.route('/debug-users')
def debug_users():
    db  = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM users")
    users = cur.fetchall()
    cur.execute("SHOW COLUMNS FROM users")
    cols  = cur.fetchall()
    cur.close()
    db.close()
    return f"<pre style='font-size:16px'>COLUMNS:\n{cols}\n\nUSERS:\n{users}</pre>" 

def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'admin' not in session:
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

@app.route('/admin-dashboard')
@admin_required
def admin_dashboard():
    db  = get_db()
    cur = db.cursor()

    cur.execute("SELECT COUNT(*) FROM students")
    student_count = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM teachers")
    teacher_count = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM donations")
    donation_count = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM feedback")
    feedback_count = cur.fetchone()[0]

    cur.close()
    db.close()

    return render_template('admin-dashboard.html',
                           students=student_count,
                           teachers=teacher_count,
                           donations=donation_count,
                           feedbacks=feedback_count)

# ── STUDENTS ────────────────────────────────────────────────────

@app.route('/admin/students')
@admin_required
def admin_students():
    db  = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM students")
    students = cur.fetchall()
    cur.close()
    db.close()
    return render_template('students.html', students=students)

@app.route('/admin/add-student', methods=['GET', 'POST'])
@admin_required
def add_student():
    if request.method == 'POST':
        name         = request.form.get('name', '').strip()
        age          = request.form.get('age', '').strip()
        standard     = request.form.get('standard', '').strip()
        gender       = request.form.get('gender', '').strip()
        guardian     = request.form.get('guardian', '').strip()
        contact      = request.form.get('contact', '').strip()
        address      = request.form.get('address', '').strip()
        scholarship  = request.form.get('scholarship', '').strip()
        activities   = ','.join(request.form.getlist('activities'))
        marks_math   = request.form.get('marks_math') or None
        marks_english= request.form.get('marks_english') or None
        marks_science= request.form.get('marks_science') or None
        marks_hindi  = request.form.get('marks_hindi') or None
        marks_sst    = request.form.get('marks_sst') or None
        total_marks  = request.form.get('total_marks') or None
        grade        = request.form.get('grade', '').strip()
        remarks      = request.form.get('remarks', '').strip()

        db  = get_db()
        cur = db.cursor()
        cur.execute(
            """INSERT INTO students
               (name, age, standard, gender, guardian, contact, address, scholarship,
                activities, marks_math, marks_english, marks_science, marks_hindi,
                marks_sst, total_marks, grade, remarks)
               VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
            (name, age, standard, gender, guardian, contact, address, scholarship,
             activities, marks_math, marks_english, marks_science, marks_hindi,
             marks_sst, total_marks, grade, remarks)
        )
        db.commit()
        cur.close()
        db.close()
        return render_template('add_student.html', success=name)

    return render_template('add_student.html')

@app.route('/admin/delete-student/<int:id>')
@admin_required
def delete_student(id):
    db  = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM students WHERE id=%s", (id,))
    db.commit()
    cur.close()
    db.close()
    return redirect(url_for('admin_students'))

# ── TEACHERS ────────────────────────────────────────────────────

@app.route('/admin/teachers')
@admin_required
def admin_teachers():
    db  = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM teachers")
    teachers = cur.fetchall()
    cur.close()
    db.close()
    return render_template('teachers.html', teachers=teachers)

@app.route('/admin/add-teacher', methods=['GET', 'POST'])
@admin_required
def add_teacher():
    if request.method == 'POST':
        name          = request.form.get('name', '').strip()
        qualification = request.form.get('qualification', '').strip()
        subject       = request.form.get('subject', '').strip()
        contact       = request.form.get('contact', '').strip()
        email         = request.form.get('email', '').strip()

        db  = get_db()
        cur = db.cursor()
        try:
            cur.execute(
                "INSERT INTO teachers (name, qualification, subject, contact, email) VALUES (%s,%s,%s,%s,%s)",
                (name, qualification, subject, contact, email)
            )
            db.commit()
        except Exception:
            cur.execute(
                "INSERT INTO teachers (name, subject, phone) VALUES (%s,%s,%s)",
                (name, subject, contact)
            )
            db.commit()
        cur.close()
        db.close()
        return render_template('add_teacher.html', success=name)

    return render_template('add_teacher.html')

@app.route('/admin/delete-teacher/<int:id>')
@admin_required
def delete_teacher(id):
    db  = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM teachers WHERE id=%s", (id,))
    db.commit()
    cur.close()
    db.close()
    return redirect(url_for('admin_teachers'))

# ── DONATIONS (view) ────────────────────────────────────────────

@app.route('/admin/donations')
@admin_required
def admin_donations():
    db  = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM donations ORDER BY id DESC")
    donations = cur.fetchall()
    cur.close()
    db.close()
    return render_template('donations.html', donations=donations)

# ── FEEDBACK (view) ─────────────────────────────────────────────

@app.route('/admin/feedback')
@admin_required
def admin_feedback():
    db  = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM feedback ORDER BY id DESC")
    feedbacks = cur.fetchall()
    cur.close()
    db.close()
    return render_template('admin_feedback.html', feedbacks=feedbacks)




# ── ADD ADMIN ────────────────────────────────────────────────────

@app.route('/admin/add-admin', methods=['GET', 'POST'])
@admin_required
def add_admin():
    if request.method == 'POST':
        username         = request.form.get('username', '').strip()
        fullname         = request.form.get('fullname', '').strip()
        password         = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()

        # Server-side validations
        if len(username) < 3:
            return render_template('add_admin.html', error='Username must be at least 3 characters.')
        if len(password) < 6:
            return render_template('add_admin.html', error='Password must be at least 6 characters.')
        if password != confirm_password:
            return render_template('add_admin.html', error='Passwords do not match.')

        # Check if username already exists
        db  = get_db()
        cur = db.cursor(dictionary=True)
        cur.execute("SELECT id FROM users WHERE username=%s", (username,))
        existing = cur.fetchone()
        if existing:
            cur.close(); db.close()
            return render_template('add_admin.html', error=f'Username "{username}" already exists.')

        # Hash password with bcrypt
        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        cur.execute(
            "INSERT INTO users (username, password) VALUES (%s, %s)",
            (username, hashed)
        )
        db.commit()
        cur.close()
        db.close()
        return render_template('add_admin.html', success=username)

    return render_template('add_admin.html')

# ── LOGOUT ──────────────────────────────────────────────────────

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

# ══════════════════════════════════════════════════════════════

if __name__ == '__main__':
    app.run(debug=True)