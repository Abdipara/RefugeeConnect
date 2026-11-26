
import sqlite3
from pathlib import Path

# Database location
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "refugeeconnect.db"


# Connect to database
def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


# Create database tables
def init_db():
    connection = get_db_connection()

    connection.executescript("""

    -- 1. USERS TABLE
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL CHECK (
            role IN ('job_seeker', 'mentor', 'employer')
        ),
        education TEXT,
        experience TEXT,
        bio TEXT,
        location TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );

    -- 2. JOBS TABLE
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        employer_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        company TEXT NOT NULL,
        description TEXT NOT NULL,
        location TEXT,
        job_type TEXT,
        status TEXT DEFAULT 'open'
            CHECK (status IN ('open', 'closed')),
        is_demo INTEGER NOT NULL DEFAULT 0
            CHECK (is_demo IN (0, 1)),
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY (employer_id)
            REFERENCES users(id)
    );

    -- 3. APPLICATIONS TABLE
    CREATE TABLE IF NOT EXISTS applications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        job_id INTEGER NOT NULL,
        applicant_id INTEGER NOT NULL,
        cover_letter TEXT,
        status TEXT DEFAULT 'pending'
            CHECK (
                status IN ('pending', 'reviewed', 'accepted', 'rejected')
            ),
        applied_at DATETIME DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY (job_id) REFERENCES jobs(id),
        FOREIGN KEY (applicant_id) REFERENCES users(id),

        UNIQUE(job_id, applicant_id)
    );

    -- 4. MENTORSHIP REQUESTS TABLE
    CREATE TABLE IF NOT EXISTS mentorship_requests (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        mentor_id INTEGER NOT NULL,
        mentee_id INTEGER NOT NULL,
        message TEXT,
        status TEXT DEFAULT 'pending'
            CHECK (
                status IN ('pending', 'accepted', 'rejected')
            ),
        requested_at DATETIME DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY (mentor_id) REFERENCES users(id),
        FOREIGN KEY (mentee_id) REFERENCES users(id),

        CHECK (mentor_id != mentee_id)
    );

    -- 5. SKILLS TABLE
    CREATE TABLE IF NOT EXISTS skills (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        skill_name TEXT NOT NULL,
        proficiency TEXT CHECK (
            proficiency IN ('Beginner', 'Intermediate', 'Advanced')
        ),

        FOREIGN KEY (user_id) REFERENCES users(id),
        UNIQUE(user_id, skill_name)
    );

    -- Indexes for faster searching
    CREATE INDEX IF NOT EXISTS idx_jobs_employer
        ON jobs(employer_id);

    CREATE INDEX IF NOT EXISTS idx_applications_user
        ON applications(applicant_id);

    CREATE INDEX IF NOT EXISTS idx_mentorship_mentor
        ON mentorship_requests(mentor_id);

    CREATE INDEX IF NOT EXISTS idx_skills_user
        ON skills(user_id);

    """)

    connection.commit()
    connection.close()

    print("RefugeeConnect database initialized successfully!")
    print("Five database tables are ready.")


if __name__ == "__main__":
    init_db()
