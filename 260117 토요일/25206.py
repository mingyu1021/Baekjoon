import sys

CREDIT_GRADE = {"A+": 4.5, "A0": 4.0, "B+": 3.5, "B0": 3.0, "C+": 2.5, "C0": 2.0, "D+": 1.5, "D0": 1.0, "F": 0.0}
grade_sum = 0
credit_sum = 0

for i in range(20):
    subject, credit, grade = map(str, sys.stdin.readline().split())
    if grade != "P":
        credit_sum += float(credit)
        grade_sum += CREDIT_GRADE[grade] * float(credit)


print(round(grade_sum/credit_sum, 6))