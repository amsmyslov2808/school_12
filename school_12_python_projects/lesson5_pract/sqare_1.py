import turtle

# Скрываем значок черепашки, чтобы на рисунке осталась только линия.
turtle.hideturtle()

# Задаём цвет пера в формате RGB, где каждый компонент от 0 до 255.
turtle.colormode(255)
r = 83
g = 67
b = 170
turtle.pencolor(r, g, b)

turtle.pensize(5)

# Рисуем четыре стороны длиной 100 с поворотами направо на 90°.
for _ in range(4):
    turtle.forward(100)
    turtle.right(90)


# Оставляем окно открытым до закрытия пользователем.
turtle.done()
