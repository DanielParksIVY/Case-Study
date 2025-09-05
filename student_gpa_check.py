# Author: Your Name
# File Name: student_gpa_check.py
# Description:
# This app collects student names and GPAs, then checks if the student qualifies
# for the Dean's List (GPA >= 3.5) or the Honor Roll (GPA >= 3.25). 
# Input stops when the user enters 'ZZZ' as the last name.

while True:
    last_name = input("Enter the student's last name (or 'ZZZ' to quit): ")
    if last_name.upper() == 'ZZZ':
        print("Exiting program. Goodbye!")
        break
    first_name = input("Enter the student's first name: ")
    try:
        gpa = float(input("Enter the student's GPA (e.g., 3.5): "))
    except ValueError:
        print("Invalid GPA input. Please enter a valid float number.")
        continue
    print(f"\nStudent: {first_name} {last_name}")
    if gpa >= 3.5:
        print("Congrats! You made the Dean's List.")
    elif gpa >= 3.25:
        print("Great job, Superstar! You're Honor Roll-ing.")
    else:
        print("Keep working hard to reach the Honor Roll or Dean's List.")