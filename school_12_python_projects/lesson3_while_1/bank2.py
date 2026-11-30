money = 0
final_money = 0
percent = 0
current_year = 0

money = float(input("Введите сумму денег, которую вы кладёте в банк: "))

final_money = float(input("Введите сумму денег, к которой вы хотите прийти: "))

percent = float(input("Введите процент, который вам назначил банк: "))

current_year = 0

# Считаем годы до достижения цели. Если на счёте уже достаточно денег,
# тело цикла не выполнится и число лет останется равным нулю.
while money < final_money:
    current_year += 1

    # За год остаток увеличивается на заданный процент от текущей суммы.
    money = money + money * percent / 100

    print(f"Прошёл {current_year} год. Сумма на счету = {money:.2f}")

print(f"Чтобы на счету получить {money:.2f} Вам понадобиться {current_year} лет")
