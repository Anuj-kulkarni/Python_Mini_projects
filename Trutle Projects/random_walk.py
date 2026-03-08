from turtle import Turtle
import random

tim = Turtle()
colors = ["red", "blue", "green"]
direction = [30, 90, 180, 270]
tim.pensize(10)
tim.speed(10)

for _ in range(300):
    tim.color(random.choice(colors))
    tim.forward(100)
    tim.setheading(random.choice(direction))

Turtle.exitonclick()
