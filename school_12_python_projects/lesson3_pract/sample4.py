count_students = 0
student_number = 0

current_mark = 0

sum_marks = 0
avg_marks = 0

count_students = int(input("введите количество оцениваемых студентов: "))

while student_number < count_students:
    student_number += 1

    current_mark = int(input(f"введите оценку {student_number} студента: "))

    sum_marks += current_mark


avg_marks = sum_marks / count_students


print(f"среднее арифметическое оценок студентов = {avg_marks:.1f}")
