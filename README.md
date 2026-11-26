
# RefugeeConnect

## Unlocking Displaced Talent: Pathways for Skilled Refugees

RefugeeConnect is a web-based demonstration platform designed to connect skilled refugees and asylum seekers with employment opportunities, professional mentors, and skills-development support.

The project aims to help skilled displaced people showcase their abilities, access career opportunities, and develop their professional careers.

**Project Status:** Demonstration prototype. Sample accounts and job listings are fictional and are not confirmed vacancies, verified qualifications, or real employer partnerships.

---

## 1. Project Objectives

- Connect skilled refugees and asylum seekers with employment opportunities.
- Help job seekers showcase their professional skills.
- Connect job seekers with professional mentors.
- Support professional development and career growth.
- Promote inclusion and equal access to opportunities.

## 2. Main Features

### Job Seekers
- Register and log in securely.
- Browse available job listings.
- Apply for jobs using a cover letter.
- Track job application statuses.
- Add and manage professional skills.
- Find professional mentors.
- Send mentorship requests.

### Mentors
- Register and log in as a mentor.
- View mentorship requests.
- Review and accept or reject requests.

### Employers
- Register and log in as an employer.
- Post job opportunities.
- View submitted job applications.
- Review applications and update their statuses.

### General Features
- Role-based dashboards.
- Password hashing.
- User authentication.
- Responsive website design.
- SQLite database integration.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML | Website structure |
| CSS | Website design |
| SQLite | Database |
| Flask-Login | User authentication |
| Werkzeug | Password hashing |
| Visual Studio Code | Development environment |

## 4. Project Folder Structure

```text
RefugeeConnect/
│
├── app.py
├── database.py
├── models.py
├── check_database.py
├── add_sample_jobs.py
├── refugeeconnect.db
│
├── templates/
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   ├── jobs.html
│   ├── post_job.html
│   ├── apply_job.html
│   └── other feature templates
│
├── static/
│   └── style.css
│
├── README.md
│
└── venv/
```

## 5. Installation and Setup (Windows)

### Step 1: Install Python

Install Python 3 on your computer.

Check the installation:

```powershell
python --version
```

### Step 2: Open the Project Folder

Open PowerShell and run:

```powershell
cd $env:USERPROFILE\Desktop\RefugeeConnect
```

### Step 3: Create a Virtual Environment

```powershell
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Command Prompt:

```cmd
venv\Scripts\activate.bat
```

### Step 5: Install Required Packages

```powershell
python -m pip install Flask Flask-Login
```

### Step 6: Run the Application

```powershell
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

The application initializes the SQLite database when it starts.

## 6. Database Design

RefugeeConnect uses SQLite with five main database tables.

| Table | Description |
|---|---|
| users | Stores user accounts and roles |
| jobs | Stores job opportunities |
| applications | Stores job applications |
| mentorship_requests | Stores mentorship requests |
| skills | Stores professional skills |

The database uses primary keys, foreign keys, and constraints to maintain data relationships.

## 7. How to Test the Application

Use fictional accounts and sample information.

1. Register a Job Seeker account.
2. Log in as a Job Seeker.
3. Browse available jobs.
4. Submit a job application.
5. View your job applications.
6. Add professional skills.
7. Find a registered mentor.
8. Send a mentorship request.
9. Log in as a Mentor.
10. Review and respond to mentorship requests.
11. Log in as an Employer.
12. Post a job opportunity.
13. Review job applications.
14. Update application statuses.

## 8. Privacy and Security

- Passwords are stored using password hashing.
- Users access features according to their account roles.
- Do not enter real refugee identity documents or sensitive personal information into this demonstration.
- Sample job listings are clearly identified as demo listings.
- Self-reported qualifications are not independently verified.
- The development secret key must be replaced with a strong secret key before public deployment.
- Additional security testing is required before real-world use.

## 9. Sustainable Development Goals (SDGs)

RefugeeConnect aims to support the following Sustainable Development Goals:

- **SDG 4:** Quality Education.
- **SDG 8:** Decent Work and Economic Growth.
- **SDG 10:** Reduced Inequalities.
- **SDG 17:** Partnerships for the Goals.

These are intended areas of alignment, not claims of measured impact or formal partnerships.

## 10. Current Limitations

- This is a demonstration prototype.
- Sample job listings and accounts are fictional.
- Employers and mentors are not independently verified.
- Job vacancies are not confirmed real vacancies.
- The application uses a local development server.
- Further testing and security improvements are needed before production deployment.

## 11. Future Improvements

Possible future improvements include:

- Complete professional profile management.
- Job search and filtering.
- Email notifications.
- Multilingual support.
- Improved accessibility.
- Employer and mentor verification.
- Automated testing.
- Secure production deployment.

## 12. Conclusion

RefugeeConnect is designed to help skilled refugees and asylum seekers connect with employment opportunities, professional mentors, and skills-development resources.

The project promotes inclusion, professional growth, and equal access to opportunities.

**Building pathways to opportunity and inclusion.**
