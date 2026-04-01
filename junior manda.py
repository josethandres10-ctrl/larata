import csv
import os

file = "students.csv"

def create_file():
    if not os.path.exists(file):
        f = open(file, "w", newline="")
        writer = csv.writer(f)
        writer.writerow(["id", "name", "age"])
        f.close()

def read_data():
    create_file()
    f = open(file, "r")
    data = list(csv.reader(f))
    f.close()
    return data

def save_data(data):
    f = open(file, "w", newline="")
    writer = csv.writer(f)
    writer.writerows(data)
    f.close()

# VALIDACIONES (repiten solo la pregunta)
def ask_id():
    student_id = input("ID: ")
    if student_id.isdigit():
        return student_id
    else:
        print("Only numbers")
        return ask_id()

def ask_name():
    name = input("Name: ")
    if name.isalpha():
        return name
    else:
        print("Only letters")
        return ask_name()

def ask_age():
    age = input("Age: ")
    if age.isdigit():
        return age
    else:
        print("Only numbers")
        return ask_age()

# FUNCIONES
def add_student():
    student_id = ask_id()
    name = ask_name()
    age = ask_age()

    f = open(file, "a", newline="")
    writer = csv.writer(f)
    writer.writerow([student_id, name, age])
    f.close()

    print("Student added")

def view_students():
    data = read_data()

    if len(data) <= 1:
        print("No students")
        return

    for row in data[1:]:
        print("ID:", row[0], "| Name:", row[1], "| Age:", row[2])

def search_student():
    data = read_data()
    search = input("Enter ID or Name: ")

    found = False

    for row in data[1:]:
        if row[0] == search or row[1].lower() == search.lower():
            print("Found:", row)
            found = True

    if not found:
        print("Not found")

def delete_student():
    data = read_data()
    search = input("Enter ID or Name: ")

    new_data = [data[0]]
    deleted = False

    for row in data[1:]:
        if row[0] != search and row[1].lower() != search.lower():
            new_data.append(row)
        else:
            deleted = True

    save_data(new_data)

    if deleted:
        print("Deleted")
    else:
        print("Not found")

# MENU
def menu():
    print("\n1 Add")
    print("2 View")
    print("3 Search")
    print("4 Delete")
    print("5 Exit")

    option = input("Choose: ")

    if option == "1":
        add_student()
        menu()

    elif option == "2":
        view_students()
        menu()

    elif option == "3":
        search_student()
        menu()

    elif option == "4":
        delete_student()
        menu()

    elif option == "5":
        print("Bye")

    else:
        print("Invalid option")
        return menu()

menu()