import turtle

# Скрываем значок черепашки и задаём скорость рисования.
turtle.hideturtle()
turtle.speed(10)

# Задаём цвет пера в формате RGB, где каждый компонент от 0 до 255.
turtle.colormode(255)
r = 83
g = 67
b = 170
turtle.pencolor(r, g, b)

turtle.pensize(5)

# Начинаем спираль с отрезка длиной 100, направленного вниз.
turtle.right(90)
distance = 100

# Рисуем 20 отрезков, каждый раз поворачивая налево под прямым углом.
for i in range(1, 20 + 1):
    turtle.forward(distance)
    turtle.left(90)

    # После каждой пары отрезков уменьшаем длину на 10.
    if i % 2 == 0:
        distance -= 10


# Оставляем окно открытым до закрытия пользователем.
turtle.done()
