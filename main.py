# Set the screen for turtle graphics, including its size and title Set the screen colour as per your choice Create a star using turtle

import turtle
Sc = turtle.Screen()
Sc.setup(500, 500)
turtle.title("sketchpad")
Sc.bgcolor("orange")

turtle.pendown()
for i in range(5):
    turtle.forward(200)
    turtle.right(144)
turtle.done()