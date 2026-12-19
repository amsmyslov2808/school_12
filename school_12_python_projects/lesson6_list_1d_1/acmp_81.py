count_watermellons = 0
watermellons = []

count_watermellons = int(input("введите количество арбузов: "))

# Повторяем ввод для каждого арбуза. Номер повторения не нужен, поэтому используем _.
for _ in range(count_watermellons):
    current_watermellon = int(input("введите вес текущего арбуза: "))
    # Добавляем введённый вес в конец списка.
    watermellons.append(current_watermellon)

print(watermellons)

# Берём вес первого арбуза за начальный минимум и максимум.
# Для этого в списке должен быть хотя бы один вес.
min_value = watermellons[0]
max_value = watermellons[0]

# Сравниваем каждый вес с найденными минимумом и максимумом.
# Обновляем минимум при меньшем весе, а максимум — при большем.
for item in watermellons:
    if item < min_value:
        min_value = item

    if item > max_value:
        max_value = item

print(f"минимальное значение = {min_value}")
print(f"максимальное значение = {max_value}")
