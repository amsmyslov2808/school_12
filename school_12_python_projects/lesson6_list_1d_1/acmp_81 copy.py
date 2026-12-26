count_watermellons = 0
watermellons = []

count_watermellons = int(input())
watermellons = list(map(int, input().split()))

min_value = watermellons[0]
max_value = watermellons[0]

for item in watermellons:
    if item < min_value:
        min_value = item

    if item > max_value:
        max_value = item

print(f"{min_value} {max_value}")
