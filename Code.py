import pandas as pd
import random
from datetime import datetime, timedelta

# --- Configuration ---
num_jobs = 168  # Number of job openings
departments = ["IT", "HR", "Sales", "Finance"]
job_types = ["Permanent", "Contract"]
countries = {
    "India": ["Bengaluru", "Mumbai", "Delhi"],
    "China": ["Shanghai", "Beijing", "Shenzhen"],
    "Europe": ["Berlin", "London", "Paris"]
}
recruiters = ["Priya Sharma", "Rahul Mehta", "Ananya Gupta", "Karan Singh", "Neha Verma", "Riya Patel"]

# --- Helper Function to create random dates ---
def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

# --- Base Dates ---
start_date = datetime(2024, 11, 1)
end_date = datetime(2025, 10, 1)

# --- Data Generation ---
data = []

for i in range(1, num_jobs + 1):
    job_id = f"J{i:03d}"
    department = random.choice(departments)
    job_band = random.randint(1, 6)
    job_type = random.choice(job_types)
    country = random.choice(list(countries.keys()))
    city = random.choice(countries[country])
    recruiter = random.choice(recruiters)

    # Job open and close dates
    open_date = random_date(start_date, end_date)
    close_date = open_date + timedelta(days=random.randint(10, 60))

    # Job openings assigned (1–10)
    openings = random.randint(1, 10)

    # Applications received = openings × (3 or 4 or 5)
    multiplier = random.choice([3, 4, 5])
    applications_received = openings * multiplier

    # Status logic
    status_choice = random.choices(
        ["Open", "Closed", "Hired"],
        weights=[0.2, 0.4, 0.4],
        k=1
    )[0]

    # Hires (only if status = Hired)
    if status_choice == "Hired":
        positions_filled = openings
    elif status_choice == "Closed":
        positions_filled = random.randint(0, openings - 1)
    else:  # Open
        positions_filled = 0

    # Random time to hire (if closed or hired)
    avg_time_to_hire = random.randint(15, 45) if status_choice != "Open" else None

    # Salary range logic
    avg_salary_offered = random.randint(40000, 120000)

    # Satisfaction score (for closed/hired)
    satisfaction = round(random.uniform(3.0, 5.0), 1) if status_choice != "Open" else None

    # Append record
    data.append({
        "JobID": job_id,
        "Department": department,
        "JobBand": job_band,
        "JobType": job_type,
        "Country": country,
        "City": city,
        "RecruiterName": recruiter,
        "OpenDate": open_date.date(),
        "CloseDate": close_date.date(),
        "JobOpenings": openings,
        "ApplicationsReceived": applications_received,
        "PositionsFilled": positions_filled,
        "AvgTimeToHire(Days)": avg_time_to_hire,
        "AvgSalaryOffered": avg_salary_offered,
        "ApplicationStatus": status_choice,
        "SatisfactionScore": satisfaction
    })

# --- Create DataFrame ---
df = pd.DataFrame(data)

# --- Save to Excel ---
df.to_excel("Recruitment_Hiring_Trends.xlsx", index=False)

print("✅ Recruitment_Hiring_Trends.xlsx file generated successfully!")
print(df.head(10))
