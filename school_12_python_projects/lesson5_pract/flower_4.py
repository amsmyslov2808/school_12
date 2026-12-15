import turtle

# Скрываем значок черепашки и задаём скорость рисования.
turtle.hideturtle()
turtle.speed(5)

# Задаём цвет пера в формате RGB, где каждый компонент от 0 до 255.
turtle.colormode(255)
r = 0
g = 0
b = 0
turtle.pencolor(r, g, b)

turtle.pensize(5)

# Длина стороны квадрата и угол поворота между соседними квадратами.
distance = 100
corner = 22.5

# Рисуем цветок из 12 квадратов с общим углом в точке старта.
for i in range(12):
    # Четыре отрезка с поворотами на 90° замыкают квадрат.
    for j in range(4):
        turtle.forward(distance)
        turtle.left(90)
    # Поворачиваем черепашку перед рисованием следующего квадрата.
    turtle.left(corner)

# Оставляем окно открытым до закрытия пользователем.
turtle.done()
