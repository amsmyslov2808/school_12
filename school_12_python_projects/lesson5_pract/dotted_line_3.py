import turtle

# Скрываем значок черепашки и задаём скорость рисования.
turtle.hideturtle()
turtle.speed(5)

# Задаём цвет пера в формате RGB, где каждый компонент от 0 до 255.
turtle.colormode(255)
r = 83
g = 67
b = 170
turtle.pencolor(r, g, b)

turtle.pensize(5)

# Длина одного штриха пунктира.
distance = 10

# Направляем черепашку по диагонали вниз и вправо.
turtle.right(45)

# Рисуем десять штрихов и выводим координаты начала каждого из них.
for _ in range(1, 10 + 1):
    print(f"x = {turtle.xcor()} y = {turtle.ycor()}")

    turtle.pendown()
    turtle.forward(distance)

    # Поднимаем перо и пропускаем расстояние в две длины штриха.
    turtle.penup()
    turtle.forward(distance * 2)


# Оставляем окно открытым до закрытия пользователем.
turtle.done()
