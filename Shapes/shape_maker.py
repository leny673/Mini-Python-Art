# Shape Maker - Draws a regular polygon based on user input for number of sides
import turtle

intLen = 100
# Request user input for number of sides
numOfSides = input("Enter the number of sides for your shape: ")
# Convert user input (string) to a number (int)
intSides = int(numOfSides)
# Determine angle to complete shape based off the number of sides
intAngle = 360/intSides

# After variables are set, begin drawing shape
myTurtle = turtle.Turtle()

myTurtle.begin_fill()
for x in range(intSides):
    myTurtle.forward(intLen)
    myTurtle.right(intAngle)
myTurtle.end_fill()

screen = turtle.Screen()
screen.exitonclick()