students = int(input("Entr the number of students: "))
if students <= 0:
    print("No any students data found")
else:
    hightest_marks = -1
    highest_score_student = ""
    lowest_marks = 101
    lowest_score_student = ""
    pass_number = 0
    fail_number = 0
    A_plus_number = 0
    total_marks = 0
   
    for i in range(1, students + 1):
        students_name = input(f"\nEnter the name of studens {i}: ")
        while True:
            marks = float(input(f"Enter the markes of student name {students_name}: "))
            if marks <= 0 or marks > 100:
                print("Please enter the valid number")
                
            else:
                print("Your number is valid")
                break

        if marks >= 80 and marks <= 100:
                grade = "A+"
                gpa = 5.00
        elif marks >= 70 and marks < 79:
                grade = "A"
                gpa = 4.00
        elif marks >= 60 and marks < 69:
                grade = "A-"
                gpa = 3.50
        elif marks >= 50 and marks < 59:
                grade = "B"
                gpa = 3.00
        elif marks >= 40 and marks < 49:
                grade = "C"
                gpa = 2.00
        elif marks >= 33 and marks < 39:
                grade = "D"
                gpa = 1.00
        else:
                grade = "F"
                gpa = 0.00

        if marks >=33:
            pass_number += 1
        else:
            fail_number += 1

        total_marks += marks
        if marks > hightest_marks:
                hightest_marks = marks
                highest_score_student = students_name
        if marks < lowest_marks:
                lowest_marks = marks
                lowest_score_student = students_name
           

        # print("\n" + "=" * 50)
        # print(f"Student Name: {students_name}")
        # print(f"Marks: {marks}")
        # print(f"Grade: {grade}")
        # print(f"GPA: {gpa}")
        # print("=" * 50)

       

        avarage_marks = total_marks / students
        print("\n" + "=" * 50)
        print(f"Total Students: {students}")
        print(f"Total Pass Students: {pass_number}")
        print(f"Total Fail Students: {fail_number}")
        print(f"Highest Score: {hightest_marks} by {highest_score_student}")
        print(f"Lowest Score: {lowest_marks} by {lowest_score_student}")
        print(f"Average Marks: {avarage_marks:.2f}")
        print(f"Student Name: {students_name:<15} | Marks: {marks:<5} | Grade: {grade:<5} | GPA: {gpa:.2f}")

            
                