import math

number = -1

while number < 0:
    number = int(
        input("введите число больше 0 для извлечения из него квадратного корня: ")
    )

    if number < 0:
        print("Ошибка. Число меньше 0. Введите ещё раз")

result = math.sqrt(number)

print(f"квадратный корень из {number} = {result}")
