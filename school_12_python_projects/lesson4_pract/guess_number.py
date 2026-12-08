# В игре «Угадай число» игрок выбирает сложность, а компьютер загадывает
# целое число. После каждого промаха подсказка сужает диапазон поиска.
import random

# Начальное значение "y" запускает первую партию без отдельного вопроса.
answer = "y"

while answer == "y":

    # В начале каждой партии сбрасываем загаданное число и догадку игрока.
    # Ноль используется как начальное значение, поскольку игра начинается с 1.
    comp_number = 0
    user_number = 0

    # count_tries хранит номер текущей попытки, а max_count_tries — их лимит.
    count_tries = 0
    max_count_tries = 0

    # left_side и right_side — включительные границы допустимых догадок.
    # Их начальные значения определятся после выбора сложности.
    left_side = 0
    right_side = 0

    difficult_level = 0

    is_correct_input = False

    # Повторяем запрос, пока игрок не введёт целое число от 1 до 3.
    while is_correct_input == False:
        try:
            # input() возвращает строку, а int() преобразует её в целое число.
            difficult_level = int(input("Введи уровень сложности от 1 до 3: "))

            if difficult_level >= 1 and difficult_level <= 3:
                is_correct_input = True
            else:
                print("Ошибка ввода. Уровень сложности должен быть от 1 до 3")
        except:
            # Например, при вводе слова или дроби int() выдаёт ошибку.
            print("Ошибка ввода. Ты ввел не число.")

    # Уровень сложности задаёт начальный диапазон и количество попыток.
    if difficult_level == 1:
        left_side = 1
        right_side = 10
        max_count_tries = 7
    elif difficult_level == 2:
        left_side = 1
        right_side = 100
        max_count_tries = 13
    elif difficult_level == 3:
        left_side = 1
        right_side = 1000
        max_count_tries = 20

    # randint() выбирает целое число из диапазона, включая обе границы.
    # Загаданное число остаётся одним и тем же до конца партии.
    comp_number = random.randint(left_side, right_side)
    print(
        f"Я загадал число от {left_side} до {right_side}. Попробуй отгадай. У тебя {max_count_tries} попыток"
    )
    print()

    # Запрашиваем очередную догадку, пока число не угадано и есть попытки.
    while user_number != comp_number and count_tries < max_count_tries:

        count_tries += 1

        # Сбрасываем признак корректного ввода для новой догадки.
        # Ошибочный ввод повторяет запрос с тем же номером попытки.
        is_correct_input = False

        while is_correct_input == False:
            try:
                user_number = int(
                    input(
                        f"Попытка № {count_tries} из {max_count_tries}. Введи число от {left_side} до {right_side}: "
                    )
                )

                # Проверяем догадку по текущим границам с учётом подсказок.
                if user_number >= left_side and user_number <= right_side:
                    is_correct_input = True
                else:
                    print(
                        f"Ошибка ввода. Пользовательское число должно быть от {left_side} до {right_side}"
                    )
            except:
                print("Ошибка ввода. Ты ввел не число.")

        if user_number > comp_number:
            print("Введи поменьше")
            # Загаданное число меньше догадки, поэтому убираем из диапазона
            # саму догадку и все числа больше неё.
            right_side = user_number - 1

        elif user_number < comp_number:
            print("Введи побольше")
            # Загаданное число больше догадки, поэтому убираем из диапазона
            # саму догадку и все числа меньше неё.
            left_side = user_number + 1

    # Проверяем совпадение первым, чтобы засчитать победу и на последней попытке.
    if user_number == comp_number:
        print("Поздравляю ты угадал")
        print(f"На отгадывание ты затратил {count_tries} попыток")

        # При победе оценка зависит от числа попыток, включая удачную.
        if count_tries >= 1 and count_tries <= 5:
            print("Твоя оценка - гений")
        elif count_tries >= 6 and count_tries <= 10:
            print("Твоя оценка - профи")
        elif count_tries >= 11 and count_tries <= 15:
            print("Твоя оценка - середнячок")
        else:
            print("Твоя оценка - лузер")
    else:
        print("Ты проиграл - твои попытки закончились")

    print()
    print()
    print()

    # Только строчная латинская "y" запускает следующую партию.
    answer = input("Хотите ещё раз? (y/n): ")
