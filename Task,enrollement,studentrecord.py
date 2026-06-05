# Experiment No. 2

def task_list_manager():
    tasks = []

    while True:
        print("\n— TASK LIST MANAGER —")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. Update Task")
        print("4. Display Tasks")
        print("5. Sort Tasks by Name")
        print("6. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == '1':
            name = input("Enter task name: ")
            priority = input("Enter priority: ")
            tasks.append((name, priority))
            print("Task added!")

        elif choice == '2':
            name = input("Enter task name to remove: ")
            found = False
            for t in tasks:
                if t[0] == name:
                    tasks.remove(t)
                    found = True
                    print("Task removed!")
                    break
            if not found:
                print("Task not found!")

        elif choice == '3':
            name = input("Enter task name to update: ")
            found = False
            for i in range(len(tasks)):
                if tasks[i][0] == name:
                    new_name = input("Enter new task name: ")
                    new_priority = input("Enter new priority: ")
                    tasks[i] = (new_name, new_priority)
                    print("Task updated!")
                    found = True
                    break
            if not found:
                print("Task not found!")

        elif choice == '4':
            print("\nAll Tasks:")
            if tasks:
                for t in tasks:
                    print("Task:", t[0], "| Priority:", t[1])
            else:
                print("No tasks available.")

        elif choice == '5':
            tasks.sort()
            print("Tasks sorted!")

        elif choice == '6':
            break
        else:
            print("Invalid choice!")


def enrollment_manager():
    course1 = set()
    course2 = set()

    while True:
        print("\n— STUDENT ENROLLMENT MANAGER —")
        print("1. Add student to Course 1")
        print("2. Add student to Course 2")
        print("3. Show Union")
        print("4. Show Intersection")
        print("5. Show Difference (Course1 - Course2)")
        print("6. Display Courses")
        print("7. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == '1':
            student = input("Enter student name: ")
            course1.add(student)
            print(f"{student} added to Course 1")

        elif choice == '2':
            student = input("Enter student name: ")
            course2.add(student)
            print(f"{student} added to Course 2")

        elif choice == '3':
            print("Union:", course1.union(course2))

        elif choice == '4':
            print("Intersection:", course1.intersection(course2))

        elif choice == '5':
            print("Difference (Course1 - Course2):", course1.difference(course2))

        elif choice == '6':
            print("Course 1:", course1 if course1 else "Empty")
            print("Course 2:", course2 if course2 else "Empty")

        elif choice == '7':
            break
        else:
            print("Invalid choice!")


def student_record_keeper():
    students = {}  

    while True:
        print("\n-- STUDENT RECORD KEEPER --")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Display Records")
        print("4. Delete Student")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == '1':
            name = input("Enter student name: ")
            grade = input("Enter grade: ")
            attendance = input("Enter attendance %: ")
            students[name] = {"Grade": grade, "Attendance": attendance}
            print("Record added!")

        elif choice == '2':
            name = input("Enter student name to update: ")
            if name in students:
                grade = input("Enter new grade: ")
                attendance = input("Enter new attendance %: ")
                students[name] = {"Grade": grade, "Attendance": attendance}
                print("Record updated!")
            else:
                print("Student not found!")

        elif choice == '3':
            print("\nStudent Records:")
            if students:
                for name, data in students.items():
                    print(f"{name} -> Grade: {data['Grade']}, Attendance: {data['Attendance']}%")
            else:
                print("No student records available.")

        elif choice == '4':
            name = input("Enter student name to delete: ")
            if name in students:
                del students[name]
                print("Record deleted!")
            else:
                print("Student not found!")

        elif choice == '5':
            break
        else:
            print("Invalid choice!")


def main():

    while True:
        
        print("MAIN MENU")
        print("1. Task List Manager")
        print("2. Student Enrollment Manager")
        print("3. Student Record Keeper")
        print("4. Exit")
      
        main_choice = input("Enter your choice: ")

        if main_choice == '1':
            task_list_manager()
        elif main_choice == '2':
            enrollment_manager()
        elif main_choice == '3':
            student_record_keeper()
        elif main_choice == '4':
            print("\nThank you for using the program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")



if __name__ == "__main__":
    main()