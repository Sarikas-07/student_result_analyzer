print("\n****************************************************************************")
print("------------------- Student Result analyzer ----------------------------")
print("\n****************************************************************************")
students = {}

while True:

    print("1. Add Student")
    print("2. Display Results")
    print("3. Show Top 3 Toppers")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    # ADD STUDENT
    if choice == 1:

        name = input("Enter student name: ")

        marks = []
        for i in range(3):
            m = int(input(f"Enter marks for subject {i+1}: "))
            marks.append(m)

        students[name] = marks
        print("Student added successfully!")

    # DISPLAY RESULTS
    elif choice == 2:

        if len(students) == 0:
            print("No student data available!")

        else:
            print("\n------ Student Results ------")

            for name, marks in students.items():

                total = sum(marks)
                average = total / len(marks)

                print("\nStudent:", name)
                print("Marks:", marks)
                print("Total:", total)
                print(f"Average: {average:.2f}")   #for 2 decimal points in result

                if min(marks) < 40:
                    print("Result: FAIL")
                else:
                    print("Result: PASS")

    # SHOW TOP 3 TOPPERS
    elif choice == 3:

        if len(students) == 0:
            print("No student data available!")

        else:
            avg_list = []

            for name, marks in students.items():
                avg = sum(marks) / len(marks)
                avg_list.append((name, avg))

            avg_list.sort(key=lambda x: x[1], reverse=True)

            print("\n------ Top 3 Toppers ------")

            for i in range(min(3, len(avg_list))):
                print(f"{i+1}. {avg_list[i][0]} | Average: {avg_list[i][1]:.2f}")

    # EXIT
    elif choice == 4:
        print("Program ended!")
        break

    else:
        print("Invalid choice, Please try again...")