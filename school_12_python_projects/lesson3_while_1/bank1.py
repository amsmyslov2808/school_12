money = 0
percent = 0
current_year = 0
final_year = 0
start_money = 0

money = float(input("Введите сумму денег, которую вы кладёте в банк: "))

percent = float(input("Введите процент, который вам назначил банк: "))

current_year = 0

final_year = int(input("Введите кол-во лет, на которые вы кладёте сумму в банк: "))

# Сохраняем первоначальный вклад для расчёта прибыли в конце.
start_money = money

# Одна итерация соответствует одному году вклада.
while current_year < final_year:
    current_year += 1

    # Проценты начисляются на текущий остаток вместе с прибавкой прошлых лет.
    money = money + money * percent / 100

    print(f"Прошёл {current_year} год. Сумма на счету = {money:.2f}")

profit = money - start_money
print(f"По прошествии {final_year} лет. Вы заработали = {profit:.2f}")
