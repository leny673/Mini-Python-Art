# Rainbow List

**Rainbow List** (`rainbow_list.py`) is a Turtle Graphics program that draws rows of colorful, squiggly sine wave-like lines. Each row cycles through all of the main seven rainbow colors and increases in pen thicknes to create a visualization of Python lists in action.

---

## Features

- Draws 7 rows of wavy lines, one per pen size, going vertically down the screen
- Each row goes through all 7 rainbow colors: red, orange, yellow, green, blue, indigo, and violet
- Pen size increases with each row, from thin to thick
- Black background for maximum color contrast
- Both colors and pen sizes are stored in lists to demonstrate list driven drawing logic

This program demonstrates concepts such as nested loops, list iteration, turtle positioning, and how data structures can even directly drive visual output.

![Rainbow List Screenshot/GIF](../_media/rainbowlist.gif)

---

## Future Plans

- **User Input:** Let the user choose the number of rows, wave height, pen size, or color palette before drawing
- **Export:** Save the finished drawing as an image file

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
   cd mini-python-art/rainbowlist
   ```
2. **Run the program:**
- **Windows:**
    ```bash
    python rainbow_list.py
    ```
- **macOS / Linux:**
    ```bash
    python3 rainbow_list.py
    ```

> **Note:** The drawing window will stay open when finished. Close the Turtle Graphics window manually to stop it.