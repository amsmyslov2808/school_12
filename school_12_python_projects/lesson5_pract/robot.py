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

# Рисуем квадратный контур головы со стороной 200.

# Поднимаем перо, чтобы перейти к начальной точке без линии.
turtle.penup()
turtle.goto(-100, 100)
turtle.pendown()

distance = 200
for _ in range(4):
    turtle.forward(distance)
    turtle.right(90)


# Рисуем левый квадратный глаз со стороной 40.
turtle.penup()
turtle.goto(-80, 80)
turtle.pendown()

distance = 40
for _ in range(4):
    turtle.forward(distance)
    turtle.right(90)

# Рисуем такой же глаз справа.
turtle.penup()
turtle.goto(40, 80)
turtle.pendown()

distance = 40
for _ in range(4):
    turtle.forward(distance)
    turtle.right(90)


# Переходим к верхнему левому углу прямоугольного рта.
turtle.penup()
turtle.goto(-80, -40)
turtle.pendown()

for i in range(4):
    # Чередуем горизонтальные стороны длиной 160 и вертикальные длиной 40.
    if i % 2 == 0:
        distance = 160
    else:
        distance = 40

    turtle.forward(distance)
    turtle.right(90)

# Оставляем окно открытым до закрытия пользователем.
turtle.done()
