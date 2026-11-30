day_dist = 10  # сразу за 1 день
percent = 0.1
days = 10
distant = 10
today_num = 1

while today_num <= days:
    today_num += 1

    day_dist = day_dist + day_dist * percent

    if today_num <= 7:
        distant = distant + day_dist

    print(f"день: {today_num}; дневная дистанция: {day_dist:.2f}")

print(f"дистанция за 7 дней: {distant:.2f}")
