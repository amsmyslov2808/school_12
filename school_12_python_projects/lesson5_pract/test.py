import turtle

# Скрываем значок черепашки и задаём скорость рисования.
turtle.hideturtle()
turtle.speed(5)

# Используем значения от 0 до 255 для компонентов цвета.
turtle.colormode(255)

turtle.pensize(5)

# Рисуем восемь сторон одинаковой длины.
for i in range(8):
    # На чётных итерациях выбираем красный цвет, на нечётных — синий.
    if i % 2 == 0:
        r = 255
        g = 0
        b = 0
        turtle.pencolor(r, g, b)
    else:
        r = 0
        g = 0
        b = 255
        turtle.pencolor(r, g, b)
    # После каждой стороны поворачиваем на 45°, чтобы замкнуть восьмиугольник.
    turtle.forward(110)
    turtle.left(45)

# Оставляем окно открытым до закрытия пользователем.
turtle.done()
