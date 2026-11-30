student_number = 0

current_mark = -1

sum_marks = 0
avg_marks = 0

while current_mark != 0:
    student_number += 1

    current_mark = int(input(f"введите оценку {student_number} студента: "))

    sum_marks += current_mark

student_number -= 1

if student_number > 0:
    avg_marks = sum_marks / student_number

print(f"среднее арифметическое оценок студентов = {avg_marks:.1f}")
