# Store student data in a dictionary format: `{"name": [list_of_grades]}`
# 2. Create a menu system with options:
#    - Add new student
#    - Add grade to existing student
#    - View student average and letter grade
#    - Display class statistics
#    - Exit
# 3. Calculate letter grades: A(90+), B(80-89), C(70-79), D(60-69), F(<60)
# # 4. Show class average and highest/lowest performing student

student_grade_book = {}

# to add a student to the grade book
def add_student(name):
    if name not in student_grade_book:
        student_grade_book[name] = []
        print(f"{name} was added")
    else:
        print(f"{name} already exist in Gradebook")

# to add grade to existing student
def add_grade(name, marks):
    if name in student_grade_book:
        try:
            student_grade_book[name].append(marks)
            print(f"score: {marks} added to {name}")
        except ValueError:
            print("invalid score please enter a number")
    else:
        print(f"{name} does not exist in the gradebook.")

# calculate letter grade
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    elif avg >= 50:
        return "E"
    else:
        return "F"   

# view student report
def view_student_report(name):
    if name in student_grade_book and student_grade_book[name]:
        average = sum(student_grade_book[name])/len(student_grade_book[name])
        grade = calculate_grade(average)
        print(f"Marks: {student_grade_book[name]}")
        print(f"{name}'s average is: {average:.2f}\n{name}'s grade: {grade}")
    else:
        print("student not foun in grade book")

#  show class statistics
def class_statistics():
    if not student_grade_book:
        print("no students in the gradebook")
        return
    all_averages = {}
    for name, grades in student_grade_book.items():
        if grades:
            average = sum(grades)/len(len(grades))
            all_averages[name] : average
    if not all_averages:
        print("no average has been entered yet")
        return
    
    
        

    
# 
add_student("Rita")
add_grade("Rita", 60)
view_student_report("Rita")
