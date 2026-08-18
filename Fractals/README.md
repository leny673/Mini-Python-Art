# Fractals

**Fractals** (`fractals.py`) is a Turtle Graphics program that generates a recursive fractal tree with small flowers blooming at the tips of its branches. Each run produces a unique tree.

---

## Features

- Recursive branching algorithm that splits each branch into two at a random angle
- Branch length and pen thickness shrink naturally with each level of recursion
- Small colored flowers (dots) drawn automatically at the shortest branch tips
- Flower colors randomly selected from a soft pastel palette
- Light blue background

This program demonstrates concepts such as recursion, randomization, turtle geometry, and how complex structures can emerge from simple repeating instructions.

![Fractals Screenshot/GIF](../_media/fractals.gif)

---

## Customizable Variables

The following variables at the top of the script can be adjusted to change the appearance of the tree:

| Variable | Default | Description |
|---|---|---|
| `initial_length` | `150` | Length of the trunk in pixels |
| `pen_size` | `15` | Starting pen thickness |
| `flower_colors` | Pink tones | List of colors used for the flowers at branch tips |

---

## Future Plans

- **Season Modes:** Switch between spring (flowers), summer (leaves), autumn (orange/red leaves), and winter (bare branches)
- **User Input:** Let the user set the trunk length and recursion depth before drawing
- **Multiple Trees:** Generate a full forest scene with trees at varied positions and sizes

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
   cd mini-python-art/fractals
   ```
2. **Run the program:**
- **Windows:**
    ```bash
    python fractals.py
    ```
- **macOS / Linux:**
    ```bash
    python3 fractals.py
    ```

> **Note:** When the drawing is complete, click anywhere on the Turtle Graphics window to close it.