# Picasso - Main Drawing Script
# Requires the "picasso_module.py" file in the same directory to run
import picasso_module as p
import turtle

t = turtle.Turtle()
t.speed(50)

# Draw nose and mouth
p.draw_nose(t)
p.moveTurtle(t,0,-50)
p.draw_mouth(t)

# Draw left eye and ear
p.moveTurtle(t,-50,100)
p.draw_left_eye(t)
p.moveTurtle(t,-30,0)
p.draw_left_ear(t)

# Draw right eye and ear
p.moveTurtle(t,130,0)
p.draw_right_eye(t)
p.moveTurtle(t,30,0)
p.draw_right_ear(t)

# Draw hair
p.moveTurtle(t, -150, 40)
p.draw_hair(t)

screen = turtle.Screen()
screen.exitonclick()