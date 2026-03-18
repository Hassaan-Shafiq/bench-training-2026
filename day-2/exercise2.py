

students = [
    {"name": "Ali", "scores": [85, 90, 78], "subject": "Math"},
    {"name": "Sara", "scores": [92, 88, 95], "subject": "Science"},
    {"name": "Omar", "scores": [76, 81, 79], "subject": "History"},
    {"name": "qasim", "scores": [89, 94, 91], "subject": "English"},
    {"name": "Bilal", "scores": [70, 75, 80], "subject": "Geography"}
]


def calculate_average(scores):
    total = 0
    for i in scores:
        total += i
    count = len(scores)
    average = total / count
    return average

def  get_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    else:
        return "C"


def class_topper(students):
    highest_avg = 0
    topper = None
    for student in students:
        studentAvg = calculate_average(student["scores"])
        if studentAvg > highest_avg:
            highest_avg = studentAvg
            topper = student
    return topper

def printStudents(students):
    topper = class_topper(students)
    for student in students:
        avgScore = calculate_average(student["scores"])
        studentGrade = get_grade(avgScore)
        line = f"{student['name']} | {avgScore:.2f} | {studentGrade}"
        if student == topper:
            line += " ***TOP***"
        print(line)

printStudents(students)


