# Patient records
patients = {
    1001: ("Arun Kumar", 35, "Cardiology", 500),
    1002: ("Priya Sharma", 28, "Neurology", 600),
    1003: ("Karthik Raj", 45, "Orthopaedics", 400),
    1004: ("Meena Devi", 32, "Cardiology", 500),
    1005: ("Rahul Kumar", 50, "Neurology", 600)
}

# a) Display all patient records
print("Patient Records:")

for pid, details in patients.items():
    print(pid, ":", details)

# Display patients in a particular department
department = input("\nEnter department name: ").strip().title()

print("\nPatients in", department, ":")

found = False

for pid, details in patients.items():
    if details[2].lower() == department.lower():
        print(details[0])
        found = True

if not found:
    print("No patients found in this department.")

# b) Calculate total consultation fees
total_fees = 0
max_fee = -1
max_patient = ""

for pid, details in patients.items():
    total_fees += details[3]

    if details[3] > max_fee:
        max_fee = details[3]
        max_patient = details[0]

print("\nTotal Consultation Fees: Rs.", total_fees)
print("Highest Fee Patient:", max_patient)
print("Highest Consultation Fee: Rs.", max_fee)

# c) Search patient using input
search_id = int(input("\nEnter Patient ID to search: "))

if search_id in patients:
    print("\nPatient ID:", search_id)
    print("Patient Details:", patients[search_id])
else:
    print("Patient ID not found!")

# d) Add new patient record
new_id = int(input("\nEnter new Patient ID: "))

if new_id in patients:
    print("Patient ID already exists!")
else:
    name = input("Enter patient name: ").strip()
    age = int(input("Enter patient age: "))
    dept = input("Enter department: ").strip().title()
    fee = float(input("Enter consultation fee: "))

    patients[new_id] = (name, age, dept, fee)
    print("New patient added successfully!")

# e) Write all patient records into file
with open("patient_records.txt", "w") as file:
    file.write("PATIENT RECORDS\n")

    for pid, details in patients.items():
        name, age, dept, fee = details

        file.write("\nPatient ID: " + str(pid))
        file.write("\nName: " + name)
        file.write("\nAge: " + str(age))
        file.write("\nDepartment: " + dept)
        file.write("\nConsultation Fee: Rs. " + str(fee))
        file.write("\n")

# Read and display patient file
print("\nPatient File Contents:")

with open("patient_records.txt", "r") as file:
    print(file.read())

# Generate department report
report_dept = input("\nEnter department for report: ").strip().title()

with open("department_report.txt", "w") as file:
    file.write("DEPARTMENT REPORT: " + report_dept + "\n")

    found = False

    for pid, details in patients.items():
        if details[2].lower() == report_dept.lower():
            name, age, dept, fee = details

            file.write("\nPatient ID: " + str(pid))
            file.write("\nName: " + name)
            file.write("\nAge: " + str(age))
            file.write("\nDepartment: " + dept)
            file.write("\nConsultation Fee: Rs. " + str(fee))
            file.write("\n")

            found = True

    if not found:
        file.write("No patients found.")

print("\nDepartment report saved successfully.")