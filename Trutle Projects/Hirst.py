from turtle import Turtle, Screen
import random
import turtle

tim = Turtle()

my_colors = [(244, 241, 236), (225, 231, 238), (242, 235, 239), (235, 241, 237), (213, 157, 89), (238, 214, 95), (34, 106, 151), (126, 168, 198), (152, 76, 54), (208, 134, 163)]

turtle.colormode(255)
tim.setheading(225)
tim.penup()
tim.forward(300)
tim.setheading(0)

dot_total = 100
for dots_count in range(1, dot_total + 1):
    tim.dot(20, random.choice(my_colors))
    tim.penup()
    tim.forward(50)

    if dots_count % 10 == 0:
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)

tim.hideturtle()
Screen = Screen()
Screen.exitonclick()