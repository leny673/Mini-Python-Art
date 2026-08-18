# Fractals - A recursive fractal tree with flowers at the ends of branches
import turtle
import random

# User-definable variables
initial_length = 150                                        # Initial length of the branch
pen_size = 15                                               # Initial pensize
flower_colors = ["Pink", "White", "LightPink", "LavenderBlush"]  # Flower colors

# Draws a flower at the end of the branch
def drawFlower(turtle, branch_length):
    # Random flower size
    flower_size = random.randint(3, 8)
    # Draw flower with random color
    turtle.dot(flower_size, random.choice(flower_colors))

# Recursively draws branches of the tree
def drawBranch(turtle, branch_length, pensize):
    # Random angle for branching
    angle = random.randint(25, 35)
    # Random float uniformly between 0.50 and 0.80 by which the branch length decreases
    decrease_factor = random.uniform(0.50, 0.80)

    if branch_length > 5:
        turtle.pensize(pensize)
        # Draw the branch
        turtle.forward(branch_length)
        # Right branch
        turtle.right(angle)
        drawBranch(turtle, branch_length * decrease_factor, pensize * decrease_factor)
        # Left branch
        turtle.left(2 * angle)
        drawBranch(turtle, branch_length * decrease_factor, pensize * decrease_factor)
        # Return to base position
        # turtle.penup()
        turtle.right(angle)
        turtle.backward(branch_length)
        # turtle.pendown()

    # Draw flowers on shorter branches
    if branch_length < 15:
        drawFlower(turtle, branch_length)

# Set up the turtle
screen = turtle.Screen()
screen.bgcolor("Lightblue")
my_turtle = turtle.Turtle()
my_turtle.color("Brown")
my_turtle.left(90)  # Point the turtle upwards
my_turtle.up()
my_turtle.backward(200)
my_turtle.down()
my_turtle.speed(100)

# Draw the fractal tree
drawBranch(my_turtle, initial_length, pen_size)

# Close the window on click
screen.exitonclick()