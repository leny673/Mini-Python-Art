# Rainbow Lists - Draws colorful squiggly lines with varying pen sizes using turtle graphics
import turtle

wn = turtle.Screen().bgcolor("black")

turtle.speed(100)

# Create a list of colors
liColors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
# Create a list of pensize
liPenSize = [2, 4, 6, 8, 10, 12, 14]

# Create a variable for the radius of each circle
intRadius = 15
# Y-value (position)
YPos = 100

# Move turtle to the left side of the screen
turtle.penup()
turtle.goto(-380, YPos)
turtle.left(-70)
turtle.pendown()

# Change pensize
for intPenSize in liPenSize:
    turtle.pensize(intPenSize)

    # Start drawing circles then a squiggly line (sine wave-like)
    for strColor in liColors:
        turtle.color(strColor)

        # Form a wave for each color
        for _ in range(1):
            # Loop to create the upwards curve
            for _ in range(7):
                turtle.forward(10)
                turtle.left(20)
            # Loop to create the downwards curve
            for _ in range(7):
                turtle.forward(10)
                turtle.right(20)

    # Restart position
    YPos = YPos - 25
    turtle.penup()
    turtle.goto(-380, YPos)
    turtle.pendown()


turtle.done()














