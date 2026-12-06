# Program 3: 5-Subject Marks, Percentage, and Grade Calculator

def evaluate_student():
    marks = []
    for i in range(1, 6):
        score = float(input(f"Enter marks for Subject {i} (out of 100): "))
        marks.append(score)

    total = sum(marks)
    percentage = (total / 500) * 100

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "Fail"

    print(f"Total Marks: {total:.1f} / 500 | Percentage: {percentage:.2f}% | Grade: {grade}")

if __name__ == "__main__":
    evaluate_student()
