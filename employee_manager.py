from dataclasses import dataclass, asdict
import json
import os
FILE_NAME = "employees.json"
@dataclass
class Employee:
    employee_id: int
    name: str
    department: str
    role: str
    salary: float
    status: str
def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return [] 

def save_data(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

def add_employee():
    data = load_data()
    emp_id = int(input("Employee ID: "))
    for emp in data:
        if emp["employee_id"] == emp_id:
            print("Employee ID already exists!")
            return

    name = input("Name: ")
    department = input("Department: ")
    role = input("Role: ")
    salary = float(input("Salary: "))
    if salary <= 0:
        print("Salary must be positive.")
        return

    status = input("Status (Active/Inactive): ")
    employee = Employee(
        emp_id,
        name,
        department,
        role,
        salary,
        status
    )
    data.append(asdict(employee))
    save_data(data)
    print("Employee Added Successfully!") 

def list_employees():
    data = load_data()
    if not data:
        print("No Records Found")
        return

    for emp in data:
        print("-" * 50)
        for k, v in emp.items():
            print(f"{k}: {v}") 

def search_employee():
    emp_id = int(input("Enter Employee ID: "))
    data = load_data()
    for emp in data:
        if emp["employee_id"] == emp_id:
            print(emp)
            return
    print("Employee Not Found") 

def update_employee():
    emp_id = int(input("Employee ID: "))
    data = load_data()
    for emp in data:
        if emp["employee_id"] == emp_id:
            emp["name"] = input("New Name: ")
            emp["department"] = input("Department: ")
            emp["role"] = input("Role: ")
            emp["salary"] = float(input("Salary: "))
            emp["status"] = input("Status: ")
            save_data(data)
            print("Updated Successfully")
            return
    print("Employee Not Found") 

def delete_employee():
    emp_id = int(input("Employee ID: "))
    data = load_data()
    for emp in data:
        if emp["employee_id"] == emp_id:
            data.remove(emp)
            save_data(data)
            print("Deleted Successfully")
            return
    print("Employee Not Found") 

def filter_department():
    dept = input("Department: ").lower()
    data = load_data()

    found = False
    for emp in data:
        if emp["department"].lower() == dept:
            print(emp)
            found = True
    if not found:
        print("No Employees Found") 

def filter_status():
    status = input("Status: ").lower()
    data = load_data()
    found = False
    for emp in data:
        if emp["status"].lower() == status:
            print(emp)
            found = True
    if not found:
        print("No Employees Found")

def summary():
    data = load_data()
    if not data:
        print("No Records")
        return
    total = len(data)
    active = sum(1 for emp in data if emp["status"].lower() == "active")
    highest = max(data, key=lambda x: x["salary"])
    dept_count = {}
    for emp in data:
        dept = emp["department"]
        dept_count[dept] = dept_count.get(dept, 0) + 1
    print("\n------ SUMMARY ------")
    print("Total Employees :", total)
    print("Active Employees:", active)
    print("Department Count:", dept_count)
    print("Highest Salary Employee:", highest["name"], "-", highest["salary"]) 

def menu():
    while True:
        print("\n===== Employee Records Manager =====")
        print("1. Add Employee")
        print("2. List Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Filter by Department")
        print("7. Filter by Status")
        print("8. Summary")
        print("9. Exit")
        choice = input("Enter Choice: ")

        try:
            if choice == "1":
                add_employee()
            elif choice == "2":
                list_employees()
            elif choice == "3":
                search_employee()
            elif choice == "4":
                update_employee()
            elif choice == "5":
                delete_employee()
            elif choice == "6":
                filter_department()
            elif choice == "7":
                filter_status()
            elif choice == "8":
                summary()
            elif choice == "9":
                print("Thank You")
                break
            else:
                print("Invalid Choice")

        except Exception as e:
            print("Error:", e) 
if __name__=="__main__":
    menu()
