# Shapes

**Shapes** (`shape_maker.py`) is a Turtle Graphics program that draws a polygon based on a number of sides entered by the user. The turning angle is calculated automatically from the number of sides collected from user input, so the program can produces a shape; from a triangle all the way up to a nearly perfect circle.

---

## Features

- Prompts the user to enter a number of sides before drawing
- Automatically calculates the angle for each side using `360 / sides`

This program demonstrates concepts such as user input, type conversion, loops, angle geometry, and how a single formula can create a wide variety of shapes.

![Shapes Screenshot/GIF](../_media/shapes.gif)

---

## Examples

| Input | Shape Drawn |
|---|---|
| `3` | Triangle |
| `4` | Square |
| `5` | Pentagon |
| `6` | Hexagon |
| `8` | Octagon |
| `36` | Near circle |

---

## Future Plans

- **Color Options:** Let the user choose a fill and outline color before drawing
- **Side Length Input:** Allow the user to set the side length in addition to the number of sides
- **GUI Interface:** Use Tkinter to replace the console prompt with an input field and button

---

## Requirements

Before running the program, ensure the following:

1. **Python 3.x** is installed.
2. No additional libraries are required; `turtle` should already be downloaded.

For instructions on installing Python and libraries, see [Python Installation Guide](../README.md#installing-python).

---

## Usage
In a **coding editor/environment** (e.g., VS Code, PyCharm) or directly from the command line:
- **Windows:** Command Prompt or PowerShell
- **macOS / Linux:** Terminal

### Steps:
1. **Navigate to the project folder:**
   ```bash
   cd mini-python-art/shapes
   ```
2. **Run the program:**
- **Windows:**
    ```bash
    python shape_maker.py
    ```
- **macOS / Linux:**
    ```bash
    python3 shape_maker.py
    ```
3. **Enter a number of sides** when prompted in the console, then watch the shape be drawn.

> **Note:** When the drawing is complete, click anywhere on the Turtle Graphics window to close it.