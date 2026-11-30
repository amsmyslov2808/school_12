student_number = 0

current_mark = -1

sum_marks = 0
avg_marks = 0

# Флаг разрешает первый ввод оценки. После каждого ввода спрашиваем,
# нужно ли продолжать.
is_run = True

while is_run == True:
    student_number += 1

    current_mark = int(input(f"введите оценку {student_number} студента: "))

    sum_marks += current_mark

    user_answer = input("ввести ещё одну оценку (y/n)?: ")
    # Следующая итерация будет только при точном ответе "y".
    if user_answer != "y":
        is_run = False

if student_number > 0:
    avg_marks = sum_marks / student_number

print(f"среднее арифметическое оценок студентов = {avg_marks:.1f}")
