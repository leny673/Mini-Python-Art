# Documentation: https://docs.python.org/3/library/turtle.html
# Reviewed Unit Circle (yinYang) - Create a yin-yang symbol using turtle graphics.
import turtle

myTurtle = turtle.Turtle()
myTurtle.penup()

# Yin (the black segment)
myTurtle.color('black')

myTurtle.begin_fill()
myTurtle.circle(60)
myTurtle.end_fill()

myTurtle.home()

myTurtle.begin_fill()
myTurtle.circle(120, 180)
myTurtle.end_fill()

# Yang (the white segment)
myTurtle.color('white')

myTurtle.home()
myTurtle.goto(0, 120)

myTurtle.begin_fill()
myTurtle.circle(60)
myTurtle.end_fill()

# Add the Yin and Yang Circles
myTurtle.home()
myTurtle.goto(0, 30)

myTurtle.begin_fill()
myTurtle.circle(30)
myTurtle.end_fill()

myTurtle.home()
myTurtle.goto(0, 150)

myTurtle.color('black')

myTurtle.begin_fill()
myTurtle.circle(30)
myTurtle.end_fill()

# Finalize Art
myTurtle.home()
myTurtle.pendown()
myTurtle.circle(120)
myTurtle.hideturtle()

screen = turtle.Screen()
screen.exitonclick()
