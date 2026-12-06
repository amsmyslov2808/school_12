# 1. компьютер генерирует случайное число от 1 до 100

# 2. компьютер предлагает пользователяю ввести своё число
# 3. пользователь вводит своё число
# 4. компьютер сравнивает своё число и пользовательское число

# 4.1. если польз число > комп числа то выдаётся надпись введите меньше и происходит переход на пункт 2
# 4.2. если польз число < комп числа то выдаётся надпись введите больше и происходит переход на пункт 2

# 4.3  если польз число = комп числу то выдаётся надпись вы победили и и происходит переход на пункт 5

# 5. выдача сообшия о победе пользователя
import random

answer = "y"

while answer == "y":

    comp_number = 0
    user_number = 0

    count_tries = 0
    max_count_tries = 0

    left_side = 0
    right_side = 0

    difficult_level = 0

    is_correct_input = False

    while is_correct_input == False:
        try:
            difficult_level = int(input("Введи уровень сложности от 1 до 3: "))

            if difficult_level >= 1 and difficult_level <= 3:
                is_correct_input = True
            else:
                print("Ошибка ввода. Уровень сложности должен быть от 1 до 3")
        except:
            print("Ошибка ввода. Ты ввел не число.")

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

    comp_number = random.randint(left_side, right_side)
    print(
        f"Я загадал число от {left_side} до {right_side}. Попробуй отгадай. У тебя {max_count_tries} попыток"
    )
    print()

    while user_number != comp_number and count_tries < max_count_tries:

        count_tries += 1

        is_correct_input = False

        while is_correct_input == False:
            try:
                user_number = int(
                    input(
                        f"Попытка № {count_tries} из {max_count_tries}. Введи число от {left_side} до {right_side}: "
                    )
                )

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
            right_side = user_number - 1

        elif user_number < comp_number:
            print("Введи побольше")
            left_side = user_number + 1

    if user_number == comp_number:
        print("Поздравляю ты угадал")
        print(f"На отгадывание ты затратил {count_tries} попыток")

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

    answer = input("Хотите ещё раз? (y/n): ")
