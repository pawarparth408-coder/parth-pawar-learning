
students = []

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by Name")
    print("4. Delete Student by Name")
    print("5. Exit")

    choice = input("Enter your command: ")

   
    if choice == "1":
        name = input("Enter Student Name: ")
        age = input("Enter Student Age: ")

        student = {"name": name, "age": age}
        students.append(student)

        print("STUDENT ADDED SUCCESSFULLY")

    elif choice == "2":
        if len(students) == 0:
            print("Student not found")
        else:
            for student in students:
                print("Name:", student["name"])
                print("Age:", student["age"])

    
    elif choice == "3":
        search_name = input("Enter Student Name: ")

        found = False

        for student in students:
            if student["name"].lower() == search_name.lower():
                print("Name:", student["name"])
                print("Age:", student["age"])
                found = True
                break

        if found == False:
            print("Student not found")

    
    elif choice == "4":
        delete_name = input("Enter Student Name: ")

        found = False

        for student in students:
            if student["name"].lower() == delete_name.lower():
                students.remove(student)
                print("Student deleted successfully")
                found = True
                break

        if found == False:
            print("Student not found")

    
    elif choice == "5":
        print("Thank you!")
        break