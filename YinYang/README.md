# Yin Yang

**Yin Yang** (`yin_yang.py`) is a Turtle Graphics program that draws a yin and yang symbol using filled circles and arcs. The large halves, the small inner dots, and the outer circle are all built step by step using the turtle’s circle and fill tools.

---

## Features

- Draws a complete yin-yang symbol using circle geometry
- Created from 6 separate filled shapes: the large black half, large white half, two small inner circles, and the outer ring
  - Black and white fills layered in the correct draw order to produce the final symbol
  - Outer circle drawn last as an outline
- Serves as an exercise in understanding the unit circle when building shapes using curved segments

This program demonstrates concepts such as turtle positioning, heading control, layered drawing order, and how shapes can be created entirely from circles and arcs.

![Yin Yang Screenshot/GIF](../_media/yinyang.gif)

---

## Future Plans

- **Color Customization:** Allow the user to choose custom colors for the two halves
- **Size Input:** Let the user set the radius of the symbol before drawing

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
   cd mini-python-art/yinyang
   ```
2. **Run the program:**
  - **Windows:**
    ```bash
    python yin_yang.py
    ```
  - **macOS / Linux:**
    ```bash
    python3 yin_yang.py
    ```

> **Note:** When the drawing is complete, click anywhere on the Turtle Graphics window to close it.