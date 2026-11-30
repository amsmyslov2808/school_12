a, b, c = map(int, input().split())

# a и b — множители, c — предполагаемый результат. Проверяем равенство a * b = c.
if a * b == c:
    print("YES")
else:
    print("NO")
