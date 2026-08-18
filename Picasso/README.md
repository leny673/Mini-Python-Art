# Picasso

**Picasso** is a two-file Turtle Graphics program that draws a randomized, abstract face inspired by Picasso. Every time the program runs, facial features are drawn differently. The eyes, nose, mouth, ears, and hair each have multiple possible styles chosen at random, producing a new portrait on every execution.

---

## Files

| File | Description |
|---|---|
| `picasso_main.py` | Main script - sets up the turtle and calls the drawing functions in order |
| `picasso_module.py` | Module - contains all individual drawing functions for each facial feature |

> **Note**: Both files must be in the **same directory** to run correctly.

---

## Features

- Randomized facial features on every run - eyes, nose, mouth, ears, and hair each have 2–3 possible styles
- Left and right eyes drawn independently and with their own style set
- Three hairstyles: straight strands, wavy/curly circles, or a zigzag pattern
- Modular design - all drawing logic is separated into a reusable module

This program demonstrates concepts such as modular programming, importing custom modules, randomization, and creating drawings from small reusable functions.

![Picasso Screenshot/GIF](../_media/picasso.gif)

---

## Feature Styles

| Feature | Style Options |
|---|---|
| Left Eye | Outline circle, filled black circle, star |
| Right Eye | Outline circle, filled blue circle, large green dot |
| Nose | Angled line, diagonal line, arc with half circle |
| Mouth | Upward arc (smile), straight line, downward arc (frown) |
| Ears | Semi circle, straight lines |
| Hair | Straight strands, wavy circles, zigzag lines |

---

## Future Plans

- **Color Palette:** Randomize line and fill colors
- **Background Shapes:** Add additional shapes in the background to complete the Picasso aesthetic
- **Save to Image:** Export the finished portrait as a `.png` or `.jpg` file
- **More Feature Styles:** Add more style options per facial feature

---

## Requirements

Before running the program, ensure the following:

1. **Python 3.x** is installed.
2. No additional libraries are required; `turtle` and `random` should already be downloaded as part of Python's standard library.
3. Both `picasso_main.py` and `picasso_module.py` must be in the **same directory**.

For instructions on installing Python and libraries, see [Python Installation Guide](../README.md#installing-python).

---

## Usage
In a **coding editor/environment** (e.g., VS Code, PyCharm) or directly from the command line:
- **Windows:** Command Prompt or PowerShell
- **macOS / Linux:** Terminal

### Steps:
1. **Navigate to the project folder:**
   ```bash
   cd mini-python-art/picasso
   ```
2. **Run the main script:**
- **Windows:**
    ```bash
    python picasso_main.py
    ```
- **macOS / Linux:**
    ```bash
    python3 picasso_main.py
    ```

> **Note:** When the drawing is complete, click anywhere on the Turtle Graphics window to close it. Run the program again to generate a new portrait.