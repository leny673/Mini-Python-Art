# Draw From a File - Turtle Graphics
# Requires the "draw_from_here.txt" file in the same directory to run
import turtle

def execute_turtle_commands(filename):
    t = turtle.Turtle()
    screen = turtle.Screen()
    screen.bgcolor('lightgray')
    t.penup()
    t.goto(-100, 100)

    try:
        with open(filename, 'r') as file:
            for line in file:
                # Split each line into command and value
                parts = line.strip().split()
                command = parts[0]
                try:
                    value = int(parts[1])
                except ValueError:
                    value = parts[1]

                # Execute the command
                if command == "fd":
                    t.penup()
                    t.forward(value)
                elif command == "rt":
                    t.right(value)
                elif command == "color":
                    t.color(value)
                elif command == "pensize":
                    t.pensize(value)
                elif command == "circle":
                    t.pendown()
                    t.begin_fill()
                    t.circle(value)
                    t.end_fill()
                else:
                    print(f"Unknown command: {command}")
    except FileNotFoundError:
        print("File not found. Please check the file path and try again.")
    except Exception as e:
        print(f"An error occurred: {e}")

    # Click on screen to close the window
    screen.exitonclick()

# Example usage
execute_turtle_commands("draw_from_here.txt")