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

def ask_required(prompt):
    while True:
        response = input(prompt)
        if response.strip():
            return response
        else:
            print("This field is required. Please enter a value.")

while True:
    print("\n1. Add  2. List  3. Quit")
    choice = input("Choose: ")

    if choice == '1':
        company = ask_required("Enter company name: ")
        role = ask_required("Enter role: ")
        date_applied = ask_required("Enter date applied (YYYY-MM-DD): ")
        status = ask_required("Enter application status: ")
        add_application(applications, company, role, date_applied, status)

    elif choice == '2':
        list_applications(applications)

    elif choice == '3':
        print("Exiting the application tracker.")
        break

    else:
        print("Invalid choice. Please try again.")
