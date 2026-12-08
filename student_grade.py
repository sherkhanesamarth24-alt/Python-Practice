
def calculate_grade(marks):
    average = sum(marks) / len(marks)

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 35:
        grade = "D"
    else:
        grade = "Fail"

    return average, grade


students = {
    "Sam": [85, 90, 78, 88, 92],
    "Rahul": [65, 70, 75, 80, 72],
    "Amit": [30, 40, 25, 35, 20]
}

for name, marks in students.items():
    average, grade = calculate_grade(marks)

    print("\nStudent:", name)
    print("Marks:", marks)
    print("Average:", round(average, 2))
    print("Grade:", grade)

