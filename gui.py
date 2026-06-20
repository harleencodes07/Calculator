import ast
import operator
import tkinter as tk
from importlib.resources import files

from PIL import Image, ImageTk


BG = "#fff7fb"
PINK = "#923B5B"
LIGHT_PINK = "#ffe6f0"


def safe_eval(expression):
    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.BitAnd: operator.and_,
        ast.BitOr: operator.or_,
        ast.BitXor: operator.xor,
        ast.LShift: operator.lshift,
        ast.RShift: operator.rshift,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    def solve(node):
        if isinstance(node, ast.Expression):
            return solve(node.body)

        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value

        if isinstance(node, ast.UnaryOp) and type(node.op) in operators:
            return operators[type(node.op)](solve(node.operand))

        if isinstance(node, ast.BinOp) and type(node.op) in operators:
            left = solve(node.left)
            right = solve(node.right)
            return operators[type(node.op)](left, right)

        raise ValueError("Invalid calculation")

    tree = ast.parse(expression, mode="eval")
    return solve(tree)


def main():
    window = tk.Tk()
    window.title("Everyday Calculator")
    window.geometry("500x700")
    window.configure(bg=BG)

    def click(value):
        if value == "C":
            screen.delete(0, tk.END)
            return

        if value == "=":
            expression = screen.get()
            try:
                result = safe_eval(expression)
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                screen.delete(0, tk.END)
                screen.insert(tk.END, str(result))
            except Exception:
                screen.delete(0, tk.END)
                screen.insert(tk.END, "Error")
            return

        if screen.get() == "Error":
            screen.delete(0, tk.END)

        screen.insert(tk.END, value)

    title_frame = tk.Frame(window, bg=BG)
    title_frame.pack(pady=5)

    title_label = tk.Label(
        title_frame,
        text="Everyday Calculator",
        font=("Comic Sans MS", 28),
        fg=PINK,
        bg=BG,
    )
    title_label.pack(side="left")

    image_path = files("everyday_calculator.assets").joinpath("calc.png")
    with image_path.open("rb") as image_file:
        img1 = Image.open(image_file)
        img1 = img1.resize((50, 50))
        photo1 = ImageTk.PhotoImage(img1)

    image_label1 = tk.Label(title_frame, image=photo1, bg=BG)
    image_label1.pack(side="left", padx=5)

    screen = tk.Entry(
        window,
        font=("Comic Sans MS", 24),
        bd=4,
        relief="ridge",
        bg=LIGHT_PINK,
        fg=PINK,
        justify="right",
        width=18,
    )
    screen.pack(pady=20, ipady=10)

    button_frame = tk.Frame(window, bg=BG)
    button_frame.pack(pady=30)

    def make_button(text, row, column, value=None, columnspan=1, rowspan=1):
        button = tk.Button(
            button_frame,
            text=text,
            command=lambda: click(value or text),
            width=3,
            height=2,
            font=("Comic Sans MS", 13, "bold"),
            fg=PINK,
            bg=LIGHT_PINK,
            activeforeground=PINK,
            activebackground="#ffd6e8",
        )
        button.grid(
            row=row,
            column=column,
            columnspan=columnspan,
            rowspan=rowspan,
            padx=3,
            pady=3,
            sticky="nsew",
        )

    buttons = [
        ("7", 0, 0),
        ("8", 0, 1),
        ("9", 0, 2),
        ("/", 0, 3),
        ("C", 0, 4),
        ("4", 1, 0),
        ("5", 1, 1),
        ("6", 1, 2),
        ("*", 1, 3),
        ("&", 1, 4),
        ("1", 2, 0),
        ("2", 2, 1),
        ("3", 2, 2),
        ("-", 2, 3),
        ("|", 2, 4),
        ("0", 3, 0),
        (".", 3, 1),
        ("=", 3, 2),
        ("+", 3, 3),
        ("^", 3, 4),
        ("<<", 4, 0),
        (">>", 4, 1),
    ]

    for button_text, button_row, button_column in buttons:
        make_button(button_text, button_row, button_column)

    window.mainloop()
