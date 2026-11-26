
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from models import User, create_user, get_user_by_email, get_user_by_id, verify_password
from database import init_db, get_db_connection

app = Flask(__name__)
app.config["SECRET_KEY"] = "refugeeconnect-demo-secret-key-change-before-production"

# Flask Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    return get_user_by_id(int(user_id))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        role = request.form.get("role", "")

        if not full_name or not email or not password or not role:
            flash("Please complete all required fields.", "error")
            return redirect(url_for("register"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters.", "error")
            return redirect(url_for("register"))

        if role not in ["job_seeker", "mentor", "employer"]:
            flash("Please select a valid account role.", "error")
            return redirect(url_for("register"))

        if get_user_by_email(email):
            flash("This email is already registered. Please log in.", "error")
            return redirect(url_for("login"))

        if create_user(full_name, email, password, role):
            flash("Registration successful! Please log in.", "success")
            return redirect(url_for("login"))

        flash("Registration failed. Please try again.", "error")
        return redirect(url_for("register"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = get_user_by_email(email)

        if user and verify_password(user, password):
            login_user(user)
            flash("Welcome back!", "success")
            return redirect(url_for("dashboard"))

        flash("Incorrect email or password.", "error")

    return render_template("login.html")

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", user=current_user)

@app.route("/jobs")
def jobs():
    connection = get_db_connection()

    job_list = connection.execute(
        "SELECT * FROM jobs WHERE status = 'open' ORDER BY created_at DESC"
    ).fetchall()

    connection.close()

    return render_template("jobs.html", jobs=job_list)


@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have logged out successfully.", "success")
    return redirect(url_for("home"))

@app.route("/post-job", methods=["GET", "POST"])
@login_required
def post_job():
    if current_user.role != "employer":
        flash("Only employer accounts can post jobs.", "error")
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        company = request.form.get("company", "").strip()
        description = request.form.get("description", "").strip()
        location = request.form.get("location", "").strip()
        job_type = request.form.get("job_type", "").strip()

        if not title or not company or not description or not job_type:
            flash("Please complete all required fields.", "error")
            return redirect(url_for("post_job"))

        connection = get_db_connection()

        connection.execute(
            """
            INSERT INTO jobs
            (employer_id, title, company, description, location, job_type, is_demo)
            VALUES (?, ?, ?, ?, ?, ?, 0)
            """,
            (
                current_user.id,
                title,
                company,
                description,
                location,
                job_type
            )
        )

        connection.commit()
        connection.close()

        flash("Your job has been published successfully!", "success")
        return redirect(url_for("jobs"))

    return render_template("post_job.html")


@app.route("/apply/<int:job_id>", methods=["GET", "POST"])
@login_required
def apply_job(job_id):
    if current_user.role != "job_seeker":
        flash("Only job seekers can apply for jobs.", "error")
        return redirect(url_for("jobs"))

    connection = get_db_connection()

    job = connection.execute(
        "SELECT * FROM jobs WHERE id = ? AND status = 'open'",
        (job_id,)
    ).fetchone()

    if job is None:
        connection.close()
        flash("This job is not available.", "error")
        return redirect(url_for("jobs"))

    existing_application = connection.execute(
        """
        SELECT id FROM applications
        WHERE job_id = ? AND applicant_id = ?
        """,
        (job_id, current_user.id)
    ).fetchone()

    if existing_application:
        connection.close()
        flash("You have already applied for this job.", "error")
        return redirect(url_for("jobs"))

    if request.method == "POST":
        cover_letter = request.form.get("cover_letter", "").strip()

        if not cover_letter:
            flash("Please enter your cover letter.", "error")
            connection.close()
            return redirect(url_for("apply_job", job_id=job_id))

        connection.execute(
            """
            INSERT INTO applications
            (job_id, applicant_id, cover_letter)
            VALUES (?, ?, ?)
            """,
            (job_id, current_user.id, cover_letter)
        )

        connection.commit()
        connection.close()

        flash("Your application was submitted successfully!", "success")
        return redirect(url_for("jobs"))

    connection.close()
    return render_template("apply_job.html", job=job)

@app.route("/employer/applications")
@login_required
def employer_applications():
    if current_user.role != "employer":
        flash("Only employers can view job applications.", "error")
        return redirect(url_for("dashboard"))

    connection = get_db_connection()

    applications = connection.execute(
        """
        SELECT
            applications.id,
            applications.cover_letter,
            applications.status,
            applications.applied_at,
            users.full_name,
            users.email,
            jobs.title,
            jobs.company
        FROM applications
        JOIN jobs ON applications.job_id = jobs.id
        JOIN users ON applications.applicant_id = users.id
        WHERE jobs.employer_id = ?
        ORDER BY applications.applied_at DESC
        """,
        (current_user.id,)
    ).fetchall()

    connection.close()

    return render_template(
        "employer_applications.html",
        applications=applications
    )


@app.route("/employer/application/<int:application_id>/status", methods=["POST"])
@login_required
def update_application_status(application_id):
    if current_user.role != "employer":
        flash("Only employers can update application status.", "error")
        return redirect(url_for("dashboard"))

    new_status = request.form.get("status", "")

    if new_status not in ["reviewed", "accepted", "rejected"]:
        flash("Invalid application status.", "error")
        return redirect(url_for("employer_applications"))

    connection = get_db_connection()

    connection.execute(
        """
        UPDATE applications
        SET status = ?
        WHERE id = ?
        AND job_id IN (
            SELECT id FROM jobs WHERE employer_id = ?
        )
        """,
        (new_status, application_id, current_user.id)
    )

    connection.commit()
    connection.close()

    flash("Application status updated successfully!", "success")
    return redirect(url_for("employer_applications"))


@app.route("/mentors")
@login_required
def mentors():
    if current_user.role != "job_seeker":
        flash("Only job seekers can browse mentors.", "error")
        return redirect(url_for("dashboard"))

    connection = get_db_connection()

    mentor_list = connection.execute(
        """
        SELECT id, full_name, education, experience, bio, location
        FROM users
        WHERE role = 'mentor'
        ORDER BY full_name
        """
    ).fetchall()

    connection.close()

    return render_template("mentors.html", mentors=mentor_list)


@app.route("/request-mentorship/<int:mentor_id>", methods=["GET", "POST"])
@login_required
def request_mentorship(mentor_id):
    if current_user.role != "job_seeker":
        flash("Only job seekers can request mentorship.", "error")
        return redirect(url_for("dashboard"))

    connection = get_db_connection()

    mentor = connection.execute(
        """
        SELECT id, full_name, education, experience, bio, location
        FROM users
        WHERE id = ? AND role = 'mentor'
        """,
        (mentor_id,)
    ).fetchone()

    if mentor is None:
        connection.close()
        flash("Mentor not found.", "error")
        return redirect(url_for("mentors"))

    if request.method == "POST":
        message = request.form.get("message", "").strip()

        if not message:
            connection.close()
            flash("Please write a message.", "error")
            return redirect(
                url_for("request_mentorship", mentor_id=mentor_id)
            )

        connection.execute(
            """
            INSERT INTO mentorship_requests
            (mentor_id, mentee_id, message)
            VALUES (?, ?, ?)
            """,
            (mentor_id, current_user.id, message)
        )

        connection.commit()
        connection.close()

        flash("Your mentorship request was submitted!", "success")
        return redirect(url_for("mentors"))

    connection.close()

    return render_template("request_mentorship.html", mentor=mentor)


@app.route("/mentor/requests")
@login_required
def mentor_requests():
    if current_user.role != "mentor":
        flash("Only mentors can view mentorship requests.", "error")
        return redirect(url_for("dashboard"))

    connection = get_db_connection()

    requests_list = connection.execute(
        """
        SELECT
            mentorship_requests.id,
            mentorship_requests.message,
            mentorship_requests.status,
            mentorship_requests.requested_at,
            users.full_name,
            users.email
        FROM mentorship_requests
        JOIN users
            ON mentorship_requests.mentee_id = users.id
        WHERE mentorship_requests.mentor_id = ?
        ORDER BY mentorship_requests.requested_at DESC
        """,
        (current_user.id,)
    ).fetchall()

    connection.close()

    return render_template(
        "mentor_requests.html",
        requests=requests_list
    )


@app.route("/mentor/request/<int:request_id>/status", methods=["POST"])
@login_required
def update_mentorship_status(request_id):
    if current_user.role != "mentor":
        flash("Only mentors can update mentorship requests.", "error")
        return redirect(url_for("dashboard"))

    new_status = request.form.get("status", "")

    if new_status not in ["accepted", "rejected"]:
        flash("Invalid request status.", "error")
        return redirect(url_for("mentor_requests"))

    connection = get_db_connection()

    result = connection.execute(
        """
        UPDATE mentorship_requests
        SET status = ?
        WHERE id = ? AND mentor_id = ?
        """,
        (new_status, request_id, current_user.id)
    )

    connection.commit()
    updated = result.rowcount
    connection.close()

    if updated:
        flash("Mentorship request updated successfully!", "success")
    else:
        flash("Mentorship request not found.", "error")

    return redirect(url_for("mentor_requests"))


@app.route("/my-skills", methods=["GET", "POST"])
@login_required
def my_skills():
    if current_user.role != "job_seeker":
        flash("Only job seekers can manage their skills.", "error")
        return redirect(url_for("dashboard"))

    connection = get_db_connection()

    if request.method == "POST":
        skill_name = request.form.get("skill_name", "").strip()
        proficiency = request.form.get("proficiency", "")

        if not skill_name or proficiency not in [
            "Beginner", "Intermediate", "Advanced"
        ]:
            flash("Please enter a skill and select a valid level.", "error")
        else:
            existing_skill = connection.execute(
                """
                SELECT id FROM skills
                WHERE user_id = ? AND LOWER(skill_name) = LOWER(?)
                """,
                (current_user.id, skill_name)
            ).fetchone()

            if existing_skill:
                flash("You have already added this skill.", "error")
            else:
                connection.execute(
                    """
                    INSERT INTO skills (user_id, skill_name, proficiency)
                    VALUES (?, ?, ?)
                    """,
                    (current_user.id, skill_name, proficiency)
                )
                connection.commit()
                flash("Your skill was added successfully!", "success")

        connection.close()
        return redirect(url_for("my_skills"))

    skills = connection.execute(
        """
        SELECT skill_name, proficiency
        FROM skills
        WHERE user_id = ?
        ORDER BY skill_name
        """,
        (current_user.id,)
    ).fetchall()

    connection.close()

    return render_template("my_skills.html", skills=skills)


@app.route("/my-applications")
@login_required
def my_applications():
    if current_user.role != "job_seeker":
        flash("Only job seekers can view their applications.", "error")
        return redirect(url_for("dashboard"))

    connection = get_db_connection()

    applications = connection.execute(
        """
        SELECT
            applications.id,
            applications.cover_letter,
            applications.status,
            applications.applied_at,
            jobs.title,
            jobs.company,
            jobs.location
        FROM applications
        JOIN jobs ON applications.job_id = jobs.id
        WHERE applications.applicant_id = ?
        ORDER BY applications.applied_at DESC
        """,
        (current_user.id,)
    ).fetchall()

    connection.close()

    return render_template(
        "my_applications.html",
        applications=applications
    )

if __name__ == "__main__":
    init_db()
    app.run(debug=True)



