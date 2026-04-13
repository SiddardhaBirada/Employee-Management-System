emp_ids = []
emp_names = []
emp_salaries = []

last_deleted = None

# ---------------- SAFE INPUT ----------------
def safe_input(prompt, type_func):
    while True:
        try:
            return type_func(input(prompt))
        except:
            print("Invalid input! Try again.")


# ---------------- ADD ----------------
def add_employee():
    count = safe_input("How many employees do you want to add? ", int)

    for _ in range(count):
        eid = max(emp_ids, default=0) + 1   # ✅ FIXED (no duplication)

        name = input("Enter Employee Name: ").strip()
        salary = safe_input("Enter Employee Salary: ", float)

        if salary < 0:
            salary = abs(salary)

        emp_ids.append(eid)
        emp_names.append(name)
        emp_salaries.append(salary)

        print(f"Added with ID: {eid}")


# ---------------- DISPLAY ----------------
def display_employee():
    if len(emp_ids) == 0:
        print("No Records Found")
    else:
        print("\nID\tName\tSalary")
        data = list(zip(emp_ids, emp_names, emp_salaries))
        data.sort()

        for i in data:
            print(i[0], "\t", i[1], "\t", i[2])


# ---------------- SEARCH ----------------
def search_employee():
    if len(emp_ids) == 0:
        print("No Employee Details Available")
        return

    choice = input("1.ID  2.Name: ")

    if choice == "1":
        while True:
            eid = safe_input("Enter ID: ", int)
            if eid in emp_ids:
                i = emp_ids.index(eid)
                print(emp_names[i], emp_salaries[i])
                break
            else:
                print("Invalid ID")

    elif choice == "2":
        name = input("Enter name: ").lower()
        for i in range(len(emp_names)):
            if emp_names[i].lower() == name:
                print(emp_ids[i], emp_salaries[i])
                return
        print("Not Found")


# ---------------- UPDATE ----------------
def update_employee():
    if len(emp_ids) == 0:
        print("No Employee Details Available")
        return

    while True:
        eid = safe_input("Enter ID: ", int)

        if eid in emp_ids:
            i = emp_ids.index(eid)

            print("1.Name  2.Salary  3.Both")
            ch = safe_input("Choice: ", int)

            if ch == 1:
                emp_names[i] = input("New Name: ")
            elif ch == 2:
                emp_salaries[i] = abs(safe_input("New Salary: ", float))
            elif ch == 3:
                emp_names[i] = input("New Name: ")
                emp_salaries[i] = abs(safe_input("New Salary: ", float))
            else:
                continue

            print("Updated")
            break
        else:
            print("Invalid ID")


# ---------------- DELETE ----------------
def delete_employee():
    global last_deleted

    if len(emp_ids) == 0:
        print("No Employee Details Available")
        return

    print("\n1. Delete ALL Employees")
    print("2. Delete ONE Employee")

    choice = safe_input("Enter choice: ", int)

    if choice == 1:
        confirm = input("Are you sure you want to delete ALL records? (yes/no): ").strip().lower()

        if confirm == "yes":
            emp_ids.clear()
            emp_names.clear()
            emp_salaries.clear()
            print("All employee records deleted")
        else:
            print("Cancelled")

    elif choice == 2:
        while True:
            eid = safe_input("Enter Employee ID: ", int)

            if eid in emp_ids:
                i = emp_ids.index(eid)

                confirm = input("Confirm delete? (yes/no): ").strip().lower()

                if confirm == "yes":
                    last_deleted = (emp_ids[i], emp_names[i], emp_salaries[i])

                    emp_ids.pop(i)
                    emp_names.pop(i)
                    emp_salaries.pop(i)

                    print("Employee deleted")
                else:
                    print("Cancelled")

                break
            else:
                print("Invalid ID")
    else:
        print("Invalid choice")


# ---------------- STATS ----------------
def salary_statistics():
    if len(emp_salaries) == 0:
        print("No data")
    else:
        print("Highest:", max(emp_salaries))
        print("Lowest:", min(emp_salaries))


# ---------------- MENU ----------------
def menu():
    while True:
        print("\n1.Add 2.Display 3.Search 4.Update 5.Delete 6.Stats 7.Exit")

        ch = safe_input("Choice: ", int)

        if ch == 1:
            add_employee()
        elif ch == 2:
            display_employee()
        elif ch == 3:
            search_employee()
        elif ch == 4:
            update_employee()
        elif ch == 5:
            delete_employee()
        elif ch == 6:
            salary_statistics()
        elif ch == 7:
            save_data()
            print("Data Saved. Exiting...")
            break


# ---------------- FILE HANDLING ----------------
def load_data():
    try:
        with open("employees.txt", "r") as f:
            for line in f:
                eid, name, salary = line.strip().split(",")
                emp_ids.append(int(eid))
                emp_names.append(name)
                emp_salaries.append(float(salary))
    except FileNotFoundError:
        pass


def save_data():
    with open("employees.txt", "w") as f:
        for i in range(len(emp_ids)):
            f.write(f"{emp_ids[i]},{emp_names[i]},{emp_salaries[i]}\n")


# ---------------- MAIN ----------------
load_data()
menu()