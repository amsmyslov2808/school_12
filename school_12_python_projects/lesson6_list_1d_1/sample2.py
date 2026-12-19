salaries = [100000, 150000, 350000]

print(salaries)

# В цикле по значениям item += 10000 меняет только переменную item.
# Числа в самом списке остаются прежними.
# for item in salaries:
#     item += 10000
#     print(item)

# В цикле while обращаемся к элементу по индексу и увеличиваем индекс вручную.
# i = 0
# while i < len(salaries):
#     salaries[i] += 10000
#     i += 1

# len(salaries) — количество элементов. range даёт их индексы: 0, 1, 2.
# Присваивание через salaries[i] обновляет значение прямо в списке.
for i in range(len(salaries)):
    salaries[i] += 10000


print(salaries)
