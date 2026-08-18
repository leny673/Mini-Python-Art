# Flower Maker - Using Turtle Graphics create a flower with stem and leaves
import turtle

# Setup
turtle.speed(9)
turtle.bgcolor("lightblue")
intOuterPetals = 10
intInnerPetals = 8
intOuterPetalsAngle = 360 // intOuterPetals
intInnerPetalsAngle = 360 // intInnerPetals
intDotSize = 25

# Drawing the Stem and Leaves
turtle.penup()
# Point turtle downwards and draw stem downwards
turtle.setheading(270)
turtle.pendown()
turtle.color("#006E33")
turtle.width(20)
turtle.forward(110)
# Draw the first leaf
turtle.left(45)
turtle.begin_fill()
turtle.circle(50, 90)
turtle.left(90)
turtle.circle(50, 90)
turtle.end_fill()
# Continue drawing the stem
turtle.setheading(270)
turtle.forward(70)
# Draw the second leaf
turtle.right(135)
turtle.begin_fill()
turtle.circle(50, 90)
turtle.left(90)
turtle.circle(50, 90)
turtle.end_fill()
# Finish drawing the stem
turtle.setheading(270)
turtle.forward(120)

# Center for Drawing Flower
turtle.home()
# Loop to Draw Outer Petals
for Petal in range(intOuterPetals):
    turtle.penup()
    turtle.fillcolor("#ffde06")
    turtle.begin_fill()
    if Petal % 2 == 0:
        Radius = 180
    else:
        Radius = 160
    # Draw a circle segment with a radius, but only for 45 degrees
    turtle.circle(Radius, 45)
    # Draw a circle segment with a radius of 15, for 135 degrees
    turtle.circle(15, 135)
    # Repeat the two lines above, to complete
    turtle.circle(Radius, 45)
    turtle.circle(15, 135)
    turtle.end_fill()
    turtle.right(intOuterPetalsAngle)

# Loop to Draw Inner Petals
for Petal in range(intInnerPetals):
    turtle.penup()
    turtle.fillcolor("#faa902")
    turtle.begin_fill()
    if Petal % 2 == 0:
        Radius = 150
    else:
        Radius = 130
    # Draw a circle segment with a 200 radius, but only for 40 degrees
    turtle.circle(Radius, 45)
    # Draw a circle segment with a radius of 10, for 140 degrees
    turtle.circle(15, 135)
    # Repeat the two lines above, to complete
    # 360 degrees and end up back at the start.
    turtle.circle(Radius, 45)
    turtle.circle(15, 135)
    turtle.end_fill()
    turtle.right(intInnerPetalsAngle)

# Drawing the center of the flower
turtle.forward(intDotSize)
turtle.left(90)
turtle.fillcolor("#5d2713")
turtle.begin_fill()
turtle.circle(intDotSize)
turtle.end_fill()

# Finish up
turtle.hideturtle()
turtle.done()