for bull in range(0, 10 + 1):
    for cow in range(0, 20 + 1):
        for calve in range(0, 100 + 1):
            if bull * 10 + cow * 5 + calve * 0.5 == 100 and bull + cow + calve == 100:
                print(f"bull = {bull} cow = {cow} calve = {calve}")
