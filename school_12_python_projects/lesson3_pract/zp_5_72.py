day_dist = 10  # Дистанция первого дня уже известна.
percent = 0.1
days = 10
distant = 10  # В сумму за первую неделю уже входит первый день.
today_num = 1

# День увеличивается внутри цикла, поэтому при days = 10 выводятся дни 2–11.
while today_num <= days:
    today_num += 1

    # Каждый день прибавляем 10 % к дистанции предыдущего дня.
    day_dist = day_dist + day_dist * percent

    # В недельную сумму включаем только дни со 2-го по 7-й.
    if today_num <= 7:
        distant = distant + day_dist

    print(f"день: {today_num}; дневная дистанция: {day_dist:.2f}")

print(f"дистанция за 7 дней: {distant:.2f}")
