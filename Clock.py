import turtle
import time
from datetime import datetime

turtle.bgcolor("Black")
turtle.title("Clock")

circle = turtle.Turtle()
circle.hideturtle()
circle.speed(0)
circle.pensize(7)
circle.color("White")
circle.penup()
circle.goto(0, -350)
circle.pendown()
circle.circle(350)

Number_12 = turtle.Turtle()
Number_12.color("White")
Number_12.hideturtle()
Number_12.speed(0)
Number_12.penup()
Number_12.goto(0, 270)
Number_12.pendown()
Number_12.write("12", align="center", font=("Arial", 24, "normal"))

Number_3 = turtle.Turtle()
Number_3.color("White")
Number_3.hideturtle()
Number_3.speed(0)
Number_3.penup()
Number_3.goto(300, -20)
Number_3.pendown()
Number_3.write("3", align="center", font=("Arial", 24, "normal"))

Number_6 = turtle.Turtle()
Number_6.color("White")
Number_6.hideturtle()
Number_6.speed(0)
Number_6.penup()
Number_6.goto(0, -310)
Number_6.pendown()
Number_6.write("6", align="center", font=("Arial", 24, "normal"))

Number_9 = turtle.Turtle()
Number_9.color("White")
Number_9.hideturtle()
Number_9.speed(0)
Number_9.penup()
Number_9.goto(-300, -20)
Number_9.pendown()
Number_9.write("9", align="center", font=("Arial", 24, "normal"))

Lines = turtle.Turtle()
Lines.color("White")
Lines.hideturtle()
Lines.speed(0)
for i in range(60):
    Lines.penup()
    Lines.goto(0, 0)
    Lines.setheading(90)
    Lines.right(i * 6)
    Lines.forward(325)
    if i % 5 == 0:
        Lines.pendown()
        Lines.forward(20)
    else:
        Lines.pendown()
        Lines.forward(10)

seconds_hand = turtle.Turtle()
seconds_hand.shape("arrow")
seconds_hand.color("White")
seconds_hand.pensize(1)
seconds_hand.hideturtle()
seconds_hand.speed(0)

minutes_hand = turtle.Turtle()
minutes_hand.shape("arrow")
minutes_hand.color("White")
minutes_hand.pensize(2)
minutes_hand.shapesize(stretch_wid=0.5, stretch_len=1)
minutes_hand.speed(0)

hours_hand = turtle.Turtle()
hours_hand.shape("arrow")
hours_hand.color("White")
hours_hand.pensize(4)
hours_hand.shapesize(stretch_wid=0.5, stretch_len=0.5)
hours_hand.speed(0)

segundo_anterior = None
minuto_anterior = None
hora_anterior = None

while True:
    now = datetime.now()

    if now.second != segundo_anterior:
        seconds_hand.clear()
        seconds_hand.penup()
        seconds_hand.goto(0, 0)
        seconds_hand.setheading(90)
        seconds_hand.pendown()
        seconds_hand.right(6 * now.second)
        seconds_hand.forward(250)
        segundo_anterior = now.second

    if now.minute != minuto_anterior:
        minutes_hand.clear()
        minutes_hand.penup()
        minutes_hand.goto(0, 0)
        minutes_hand.setheading(90)
        minutes_hand.pendown()
        minutes_hand.right(6 * now.minute)
        minutes_hand.forward(200)
        minuto_anterior = now.minute

    if now.hour != hora_anterior:
        hours_hand.clear()
        hours_hand.penup()
        hours_hand.goto(0, 0)
        hours_hand.setheading(90)
        hours_hand.pendown()
        hours_hand.right(30 * now.hour)
        hours_hand.forward(150)
        hora_anterior = now.hour