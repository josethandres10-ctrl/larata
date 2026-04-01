from data import read_data, save_data, add_row

def ask_name():
    name = input("Name: ")
    if name.isalpha():
        return name
    else:
        print("Only letters allowed")
        return ask_name()

def ask_age():
    try:
        age = int(input("Age: "))
        if age > 0:
            return age
        else:
            print("Invalid age")
            return ask_age()
    except:
        print("Enter a number")
        return ask_age()

def ask_id():
    student_id = input("ID: ")
    if student_id.isdigit():
        return student_id
    else:
        print("Only numbers")
        return ask_id()

def add_student():
    student_id = ask_id()
    name = ask_name()
    age = ask_age()

    add_row([student_id, name, age])
    print("Student added")

def view_students():
    data = read_data()

    if len(data) <= 1:
        print("No students")
        return

    print("\nSTUDENTS:")
    for row in data[1:]:
        print("ID:", row[0], "| Name:", row[1], "| Age:", row[2])

def search_student():
    data = read_data()
    search = input("Enter ID or Name: ")

    found = False

    for row in data[1:]:
        if row[0] == search or row[1].lower() == search.lower():
            print("Found -> ID:", row[0], "| Name:", row[1], "| Age:", row[2])
            found = True

    if not found:
        print("Student not found")

def delete_student():
    data = read_data()
    search = input("Enter ID or Name to delete: ")

    new_data = [data[0]]
    deleted = False

    for row in data[1:]:
        if row[0] != search and row[1].lower() != search.lower():
            new_data.append(row)
        else:
            deleted = True

    save_data(new_data)

    if deleted:
        print("Student deleted")
    else:
        print("Student not found")