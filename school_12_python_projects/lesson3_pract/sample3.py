print("Меню тамагочи:")
print("1. Погулять")
print("2. Уложить спать")
print("3. Покормить")
print("0. Выход")

# Начальное значение вне диапазона 0–3, поэтому цикл запросит ввод хотя бы раз.
choosen_action = -1

while choosen_action < 0 or choosen_action > 3:
    choosen_action = int(input("Введите номер действия: "))

    # Сообщаем об ошибке до следующей проверки условия цикла.
    if choosen_action < 0 or choosen_action > 3:
        print("Ошибка. Такого действия не существует")

print("Программа продолжается...")
