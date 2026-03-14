from datetime import datetime

jobs = []  # Store all job applications


def add_job():
    company = input("Enter Company Name: ")
    role = input("Enter Job Role: ")
    location = input("Enter Location: ")
    status = "Applied"
    date_applied = datetime.now().strftime("%Y-%m-%d")  # Simple date

    jobs.append([company, role, location, status, date_applied])
    print("✅ Job Added Successfully!")


def view_jobs():
    if len(jobs) == 0:
        print("No job applications found.")
        return

    print("\n--- Job Applications ---")
    print("No | Company | Role | Location | Status | Date Applied")
    print("-" * 65)

    for index, job in enumerate(jobs, start=1):
        company, role, location, status, date = job
        print(f"{index}. [{company}] , [{role}] , [{location}] , [{status}] , [{date}]")


def update_status():
    view_jobs()
    if len(jobs) == 0:
        return

    try:
        job_number = int(input("Enter job number to update: "))
    except ValueError:
        print("❌ Please enter a valid number.")
        return

    if 1 <= job_number <= len(jobs):
        new_status = input("Enter new status (Interview/Rejected/Selected): ")
        jobs[job_number - 1][3] = new_status
        print("✅ Status Updated Successfully!")
    else:
        print("❌ Invalid job number.")


def delete_job():
    view_jobs()
    if len(jobs) == 0:
        return

    try:
        job_number = int(input("Enter job number to delete: "))
    except ValueError:
        print("❌ Please enter a valid number.")
        return

    if 1 <= job_number <= len(jobs):
        jobs.pop(job_number - 1)
        print("✅ Job Deleted Successfully!")
    else:
        print("❌ Invalid job number.")


def search_job():
    keyword = input("Enter company name to search: ").lower()
    found = False

    for job in jobs:
        if keyword in job[0].lower():
            print(" | ".join(job))
            found = True

    if not found:
        print("No matching job found.")


def count_jobs():
    print("📊 Total Applications:", len(jobs))


def status_summary():
    if len(jobs) == 0:
        print("No job applications found.")
        return

    applied = interview = rejected = selected = 0

    for job in jobs:
        if job[3] == "Applied":
            applied += 1
        elif job[3] == "Interview":
            interview += 1
        elif job[3] == "Rejected":
            rejected += 1
        elif job[3] == "Selected":
            selected += 1

    print("\n📊 Application Summary")
    print("----------------------")
    print(f"Applied   : {applied}")
    print(f"Interview : {interview}")
    print(f"Rejected  : {rejected}")
    print(f"Selected  : {selected}")