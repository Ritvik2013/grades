print("STUDENT GRADE BOOK")

grades = {"Alice": 92,"Bob": 85,"Charlie": 78,"Diana": 96,"Ethan": 88}

total = 0
for student in grades:
    total += grades[student]

average = total / len(grades)
print("Class average:", average)

top_name = ""
top_score = 0

for student in grades:
    if grades[student] > top_score:
        top_score = grades[student]
        top_name = student

print("Highest scorer:", top_name, "with", top_score)

name = input("Enter a student name: ")
print(grades.get(name, "Not found"))
