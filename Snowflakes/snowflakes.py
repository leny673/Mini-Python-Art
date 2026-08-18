# Infinite Snowflakes - Create an endless display of unique snowflakes using turtle graphics.
import random
import turtle

turtle.bgcolor("lightblue")
arColors = ["cornflowerblue", "deepskyblue", "dodgerblue", "lightskyblue", "lightcyan"]
xpixels = turtle.window_width() // 2
ypixels = turtle.window_height() // 2
turtle.speed(10)

def addDetail():
    # Turn 50 degrees to draw a "branch off"
    turtle.left(50)
    turtle.forward(10 * intScale)
    turtle.backward(10 * intScale)
    # Turn to draw the detail on the other side
    turtle.right(100)
    turtle.forward(10 * intScale)
    turtle.backward(10 * intScale)
    # Reset orientation to original
    turtle.left(50)
def makeArm():
    # Draw a straight line in a direction then go back
    turtle.pensize(2)
    turtle.forward(25 * intScale)
    addDetail()
    turtle.forward(25 * intScale)
    addDetail()
    turtle.backward(50 * intScale)

# Infinite loop to continuously draw random snowflake shapes.
while True:
    # Choose a random color from the list
    xColor = random.choice(arColors)
    turtle.pencolor(xColor)
    turtle.fillcolor(xColor)
    # Lift the pen to move to a random position within the screen bounds
    turtle.penup()
    turtle.goto(random.randint(-1 * xpixels, xpixels), random.randint(-1 * ypixels, ypixels))
    turtle.pendown()
    # Choose a random scale factor and a random number of arms
    intScale = random.randint(2, 10) / 5
    numArms = random.randint(6, 12)
    angle = 360 / numArms
    turtle.begin_fill()
    # Draw the arms of the snowflake by rotating by the calculated angle between each arm
    # The angle ensures the arms are evenly spaced around the center of the snowflake
    for x in range(numArms):
        turtle.left(angle)
        makeArm()
    turtle.end_fill()