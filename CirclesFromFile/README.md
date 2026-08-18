# Circles From File

**Circles From File** (`draw_from_txt_file.py`) is a Turtle Graphics program that reads drawing instructions from a plain text file (`draw_from_here.txt`) and renders them to the screen. Rather than hardcoding shapes, the program acts as a simple command reader, parsing each line of a `.txt` file and executing it as a drawing command.

---

## Features

- Reads and parses drawing commands from an external `.txt` file
- Supports commands for movement, rotation, color, pen size, and filled circles
- Draws each circle with a fill color matching the active pen color
- Light gray background for better color contrast
- Error handling for missing files and invalid commands

This program demonstrates concepts such as file I/O, string parsing, conditional logic, and an introduction to Python's `turtle` graphics module.

![Circles From File Screenshot/GIF](../_media/circlesfromfile.gif)

---

## Supported Commands

The following commands can be written in the `.txt` instruction file:

| Command | Example | Description |
|---|---|---|
| `color` | `color red` | Sets the pen and fill color |
| `pensize` | `pensize 10` | Sets the thickness of the pen |
| `fd` | `fd 100` | Moves the turtle forward by a number of pixels |
| `rt` | `rt 90` | Rotates the turtle right by a number of degrees |
| `circle` | `circle 100` | Draws a filled circle with the given radius |

Any unrecognized commands are skipped and reported in the console.

---

## Sample Instruction File

The included `draw_from_here.txt` file draws four filled circles of decreasing size, each with a different color:

```
color red
pensize 10
fd 100
rt 90
circle 100
color blue
pensize 7
fd 100
rt 90
circle 70
...
```

You can modify this file or create your own to produce different drawings; no changes to the Python script are needed.
> **Note**: Only update the name of the file if creating your own:
```bash
execute_turtle_commands("[NAME OF FILE HERE].txt")
```

---

## Future Plans

- **More Shapes:** Add support for squares, triangles, and other polygon commands
- **Multiple Files:** Allow passing the instruction filename as a command line argument
- **Looping Commands:** Support a `repeat` command to loop a set of instructions
- **GUI File Picker:** Let users browse for and select a `.txt` file through a dialog window

---

## Requirements

Before running the program, ensure the following:

1. **Python 3.x** is installed.
2. No additional libraries are required; `turtle` should already be downloaded.
3. The instruction file (e.g., `draw_from_here.txt`) must be in the **same directory** as the script.

For instructions on installing Python and libraries, see [Python Installation Guide](../README.md#installing-python).

---

## Usage
In a **coding editor/environment** (e.g., VS Code, PyCharm) or directly from the command line:
- **Windows:** Command Prompt or PowerShell
- **macOS / Linux:** Terminal

### Steps:
1. **Navigate to the project folder:**
   ```bash
   cd mini-python-art/CirclesFromFile
   ```
2. **Run the program:**
- **Windows:**
    ```bash
    python draw_from_txt_file.py
    ```
- **macOS / Linux:**
    ```bash
    python3 draw_from_txt_file.py
    ```

> **Note:** When the drawing is complete, click anywhere on the Turtle Graphics window to close it.