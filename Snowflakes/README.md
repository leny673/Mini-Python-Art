# Snowflakes

**Snowflakes** (`snowflakes.py`) is a Turtle Graphics program that creates endless, randomly scattered snowflakes. Each one is made of evenly spaced arms with small branches, and each varies in size, number of arms, and color.

---

## Features

- Infinite loop, continuously drawing new snowflakes until the program is closed
- Each snowflake is randomly placed on the screen
- Arm count randomized between 6 and 12 with even rotational spacing calculated automatically
- Scale factor randomized so snowflakes range from small to large
- Each arm has two branches drawn symmetrically on the left and right
- Colors are chosen from a palette of blue and cyan tones on a light blue background

This program demonstrates concepts such as functions, recursion like modular drawing, randomization, infinite loops, and how geometric symmetry is achieved through rotation and calculated angles.

![Snowflakes Screenshot/GIF](../_media/snowflakes.gif)

---

## Future Plans

- **Density Setting:** Allow the user to specify how many snowflakes to draw before stopping
- **Color Themes:** Support alternate palettes through user input

---

## Requirements

Before running the program, ensure the following:

1. **Python 3.x** is installed.
2. No additional libraries are required; `turtle` and `random` should already be downloaded as part of Python's standard library.

For instructions on installing Python and libraries, see [Python Installation Guide](../README.md#installing-python).

---

## Usage
In a **coding editor/environment** (e.g., VS Code, PyCharm) or directly from the command line:
- **Windows:** Command Prompt or PowerShell
- **macOS / Linux:** Terminal

### Steps:
1. **Navigate to the project folder:**
   ```bash
   cd mini-python-art/snowflakes
   ```
2. **Run the program:**
- **Windows:**
    ```bash
    python snowflakes.py
    ```
- **macOS / Linux:**
    ```bash
    python3 snowflakes.py
    ```

> **Note:** The program runs indefinitely. Close the Turtle Graphics window manually to stop it.