from services import add_student, view_students, search_student, delete_student

def menu():
    print("\n--- STUDENTS ---")
    print("1. Add student")
    print("2. View students")
    print("3. Search student")
    print("4. Delete student")
    print("5. Exit")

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
        print("Exiting")

    else:
        print("Invalid option")
        menu()

menu()