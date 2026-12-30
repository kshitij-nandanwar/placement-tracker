applications=[]

def add_application(applications, company, role, date_applied, status):
    application = {
        "company": company,
        "role": role,
        "date_applied": date_applied,
        "status": status
    }
    applications.append(application)

def list_applications(applications):
    if not applications:
        print("No applications found.")
        return

    for index, app in enumerate(applications, start=1):
        print(f"{index} Company: {app['company']}, Role: {app['role']}, Date Applied: {app['date_applied']}, Status: {app['status']}")

list_applications(applications)
add_application(applications, "Company A", "Software Engineer", "2024-06-01", "Applied")
list_applications(applications)