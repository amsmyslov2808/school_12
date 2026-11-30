student_number = 0

# Ноль завершает ввод. Начальное значение -1 позволяет войти в цикл.
current_mark = -1

sum_marks = 0
avg_marks = 0

while current_mark != 0:
    student_number += 1

    current_mark = int(input(f"введите оценку {student_number} студента: "))

    sum_marks += current_mark

# На вводе нуля счётчик тоже увеличился. Убираем этот шаг из числа оценок.
# Сумма при прибавлении нуля осталась прежней.
student_number -= 1

# Если ноль ввели сразу, деление пропускаем и выводим начальное среднее 0.0.
if student_number > 0:
    avg_marks = sum_marks / student_number

print(f"среднее арифметическое оценок студентов = {avg_marks:.1f}")
