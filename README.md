# Everyday Calculator

Everyday Calculator is a Python calculator project that includes both a graphical calculator and a console-based calculator. The program can perform normal arithmetic operations, and the graphical version also supports bitwise calculations.

## Project Overview

This project was created to practice Python functions, dictionaries, Tkinter GUI design, and calculator logic. It has two calculator programs:

- `main.py`: A Tkinter-based calculator with a graphical interface.
- `normal_calculator.py`: A terminal-based calculator that uses functions and a dictionary to perform arithmetic operations.

The graphical calculator is designed with a simple, colorful interface using Tkinter and an image asset. It supports both everyday arithmetic and bitwise operators, making it useful for basic math as well as integer-level operations often used in programming.

## Features

- Graphical calculator interface using Tkinter.
- Console calculator version for practicing basic Python logic.
- Supports normal arithmetic operations:
  - Addition: `+`
  - Subtraction: `-`
  - Multiplication: `*`
  - Division: `/`
- Supports bitwise operations in the GUI calculator:
  - Bitwise AND: `&`
  - Bitwise OR: `|`
  - Bitwise XOR: `^`
  - Left shift: `<<`
  - Right shift: `>>`
- Clear button to reset the calculator screen.
- Error handling for invalid calculations.

## Files Used

- `main.py`: Main GUI calculator program.
- `normal_calculator.py`: Console-based calculator program.
- `calc.png`: Image used in the calculator title area.
- `border.png`: Extra image asset in the project folder.

## How It Works

The console calculator defines separate functions for each arithmetic operation:

- `add()`
- `subtract()`
- `multiply()`
- `divide()`

These functions are stored in a dictionary, where the operator symbols are the keys and the functions are the values. When the user selects an operator, the program finds the matching function from the dictionary and uses it to calculate the answer.

The GUI calculator uses Tkinter buttons to enter numbers and operators into the display. When the equals button is pressed, the expression is evaluated safely using Python's `ast` module, allowing only supported calculator operations.

## Requirements

To run this project, Python must be installed. The GUI calculator also requires Pillow for loading the image:

```bash
pip install pillow
```

## Install Globally

From this project folder, install the project as an editable package:

```bash
pip install -e .
```

After that, you can run the graphical calculator from any folder:

```bash
everyday-calculator
```

You can also run the console calculator globally:

```bash
everyday-calculator-console
```

## How to Run

To run the graphical calculator:

```bash
python main.py
```

To run the console calculator:

```bash
python normal_calculator.py
```

## Example Calculations

Normal arithmetic examples:

```text
5 + 3 = 8
10 - 4 = 6
6 * 7 = 42
20 / 5 = 4
```

Bitwise examples:

```text
5 & 3 = 1
5 | 3 = 7
5 ^ 3 = 6
8 >> 1 = 4
4 << 1 = 8
```

## Conclusion

This project combines a normal calculator and a bitwise calculator into one learning project. It demonstrates how Python can be used for both command-line programs and graphical user interfaces, while also showing how functions, dictionaries, and event-based programming work together.
