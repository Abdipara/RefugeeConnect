
from database import get_db_connection

connection = get_db_connection()

# Create a demo employer account for sample job listings
employer = connection.execute(
    "SELECT id FROM users WHERE email = ?",
    ("demo.employer@example.com",)
).fetchone()

if employer is None:
    print("Please register a demo employer account first.")
else:
    employer_id = employer["id"]

    sample_jobs = [
        (
            employer_id,
            "Junior Web Developer",
            "RefugeeConnect Demo Company",
            "Example opportunity for someone with basic HTML, CSS and Python skills.",
            "Remote - Kenya",
            "Internship"
        ),
        (
            employer_id,
            "Data Entry Assistant",
            "RefugeeConnect Demo Company",
            "Example opportunity requiring computer literacy and accurate data entry.",
            "Kakuma, Kenya",
            "Part-time"
        ),
        (
            employer_id,
            "Graphic Design Intern",
            "RefugeeConnect Demo Company",
            "Example opportunity for someone interested in graphic design and digital creativity.",
            "Remote",
            "Internship"
        )
    ]

    for job in sample_jobs:
        connection.execute(
            """
            INSERT INTO jobs
            (employer_id, title, company, description, location, job_type, is_demo)
            VALUES (?, ?, ?, ?, ?, ?, 1)
            """,
            job
        )

    connection.commit()
    print("Three sample jobs added successfully!")

connection.close()
