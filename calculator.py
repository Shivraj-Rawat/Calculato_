"""
Modern Tkinter Calculator
Features:
- Safe expression evaluation (no eval)
- Addition, subtraction, multiplication, division, percentages and square roots
- Parentheses and decimal numbers
- Live result preview
- Keyboard support: Enter/= calculate, Backspace delete, Esc clear all,
  Delete clear current expression, Ctrl+L clear all
- Resizable dark interface
"""

import ast
import math
import tkinter as tk
from tkinter import messagebox


# --------------------------- Calculator logic --------------------------- #

class SafeCalculator:
    """Evaluate only explicitly supported mathematical expressions."""

    BINARY_OPERATORS = {
        ast.Add: lambda a, b: a + b,
        ast.Sub: lambda a, b: a - b,
        ast.Mult: lambda a, b: a * b,
        ast.Div: lambda a, b: a / b,
        ast.Pow: lambda a, b: a ** b,
    }

    UNARY_OPERATORS = {
        ast.UAdd: lambda value: value,
        ast.USub: lambda value: -value,
    }

    @classmethod
    def calculate(cls, expression: str) -> float:
        expression = expression.strip()
        if not expression:
            raise ValueError("Enter a calculation first.")

        # The calculator's % key means percentage: 25% becomes 25/100.
        expression = expression.replace("%", "/100")

        # Allow a user to finish an expression without typing every closing bracket.
        if expression.count(")") > expression.count("("):
            raise ValueError("There are too many closing brackets.")
        expression += ")" * (expression.count("(") - expression.count(")"))

        try:
            tree = ast.parse(expression, mode="eval")
        except (SyntaxError, ValueError):
            raise ValueError("Please check the expression.")

        result = cls._evaluate_node(tree.body)

        if not math.isfinite(result):
            raise ValueError("The result is too large or undefined.")

        return result

    @classmethod
    def _evaluate_node(cls, node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return float(node.value)

        if isinstance(node, ast.BinOp):
            operator_type = type(node.op)
            if operator_type not in cls.BINARY_OPERATORS:
                raise ValueError("This operator is not supported.")

            left = cls._evaluate_node(node.left)
            right = cls._evaluate_node(node.right)

            if isinstance(node.op, ast.Div) and right == 0:
                raise ZeroDivisionError("Cannot divide by zero.")

            if isinstance(node.op, ast.Pow):
                if abs(right) > 100 or abs(left) > 1e100:
                    raise ValueError("That power is too large.")

            try:
                result = cls.BINARY_OPERATORS[operator_type](left, right)
            except (OverflowError, ZeroDivisionError):
                raise ValueError("This calculation is undefined.")

            if not math.isfinite(result):
                raise ValueError("The result is too large or undefined.")
            return result

        if isinstance(node, ast.UnaryOp):
            operator_type = type(node.op)
            if operator_type not in cls.UNARY_OPERATORS:
                raise ValueError("This operation is not supported.")
            return cls.UNARY_OPERATORS[operator_type](
                cls._evaluate_node(node.operand)
            )

        if isinstance(node, ast.Call):
            if (
                isinstance(node.func, ast.Name)
                and node.func.id == "sqrt"
                and len(node.args) == 1
                and not node.keywords
            ):
                value = cls._evaluate_node(node.args[0])
                if value < 0:
                    raise ValueError("Square root of a negative number is not real.")
                return math.sqrt(value)

        raise ValueError("Invalid expression.")


# ------------------------------ User interface ------------------------------ #

class CalculatorApp:
    BG = "#10131B"
    PANEL = "#191E2A"
    DISPLAY = "#202737"
    TEXT = "#F4F6FC"
    MUTED = "#929DB2"
    BUTTON = "#252D3D"
    BUTTON_HOVER = "#344057"
    ACCENT = "#6C8CFF"
    ACCENT_HOVER = "#829DFF"
    OPERATOR = "#303B52"
    DANGER = "#633D4B"

    def __init__(self, root):
        self.root = root
        self.root.title("Nova Calculator")
        self.root.geometry("390x590")
        self.root.minsize(330, 500)
        self.root.configure(bg=self.BG)

        self.expression = tk.StringVar()
        self.preview = tk.StringVar(value="Ready")
        self._preview_after_id = None

        self._build_interface()
        self._bind_shortcuts()

        self.expression.trace_add("write", self._schedule_preview)
        self.entry.focus_set()

    def _build_interface(self):
        outer = tk.Frame(self.root, bg=self.BG, padx=18, pady=18)
        outer.pack(fill="both", expand=True)

        header = tk.Frame(outer, bg=self.BG)
        header.pack(fill="x", pady=(0, 18))

        tk.Label(
            header, text="NOVA", bg=self.BG, fg=self.TEXT,
            font=("Segoe UI", 17, "bold")
        ).pack(side="left")

        tk.Label(
            header, text="CALCULATOR", bg=self.BG, fg=self.MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(side="left", padx=(9, 0), pady=(5, 0))

        display = tk.Frame(
            outer, bg=self.DISPLAY, padx=16, pady=15,
            highlightthickness=1, highlightbackground="#2B3549"
        )
        display.pack(fill="x", pady=(0, 17))

        self.entry = tk.Entry(
            display,
            textvariable=self.expression,
            bg=self.DISPLAY,
            fg=self.TEXT,
            insertbackground=self.ACCENT,
            selectbackground=self.ACCENT,
            selectforeground="#FFFFFF",
            relief="flat",
            bd=0,
            justify="right",
            font=("Segoe UI", 25),
        )
        self.entry.pack(fill="x", ipady=12)

        tk.Label(
            display,
            textvariable=self.preview,
            bg=self.DISPLAY,
            fg=self.MUTED,
            anchor="e",
            font=("Segoe UI", 12),
        ).pack(fill="x", pady=(7, 0))

        keypad = tk.Frame(outer, bg=self.BG)
        keypad.pack(fill="both", expand=True)

        for column in range(4):
            keypad.columnconfigure(column, weight=1, uniform="col")
        for row in range(6):
            keypad.rowconfigure(row, weight=1, uniform="row")

        buttons = [
            ("CE", 0, 0, self.clear_entry, self.DANGER),
            ("C", 0, 1, self.clear_all, self.DANGER),
            ("⌫", 0, 2, self.backspace, self.OPERATOR),
            ("÷", 0, 3, lambda: self.insert_text("/"), self.OPERATOR),

            ("(", 1, 0, lambda: self.insert_text("("), self.OPERATOR),
            (")", 1, 1, lambda: self.insert_text(")"), self.OPERATOR),
            ("%", 1, 2, lambda: self.insert_text("%"), self.OPERATOR),
            ("√", 1, 3, lambda: self.insert_text("sqrt("), self.OPERATOR),

            ("7", 2, 0, lambda: self.insert_text("7"), self.BUTTON),
            ("8", 2, 1, lambda: self.insert_text("8"), self.BUTTON),
            ("9", 2, 2, lambda: self.insert_text("9"), self.BUTTON),
            ("×", 2, 3, lambda: self.insert_text("*"), self.OPERATOR),

            ("4", 3, 0, lambda: self.insert_text("4"), self.BUTTON),
            ("5", 3, 1, lambda: self.insert_text("5"), self.BUTTON),
            ("6", 3, 2, lambda: self.insert_text("6"), self.BUTTON),
            ("−", 3, 3, lambda: self.insert_text("-"), self.OPERATOR),

            ("1", 4, 0, lambda: self.insert_text("1"), self.BUTTON),
            ("2", 4, 1, lambda: self.insert_text("2"), self.BUTTON),
            ("3", 4, 2, lambda: self.insert_text("3"), self.BUTTON),
            ("+", 4, 3, lambda: self.insert_text("+"), self.OPERATOR),

            ("±", 5, 0, self.toggle_sign, self.OPERATOR),
            ("0", 5, 1, lambda: self.insert_text("0"), self.BUTTON),
            (".", 5, 2, self.insert_decimal, self.BUTTON),
            ("=", 5, 3, self.calculate, self.ACCENT),
        ]

        for label, row, column, command, color in buttons:
            button = tk.Button(
                keypad,
                text=label,
                command=command,
                bg=color,
                fg=self.TEXT,
                activebackground=self.ACCENT_HOVER if label == "=" else self.BUTTON_HOVER,
                activeforeground="#FFFFFF",
                relief="flat",
                bd=0,
                cursor="hand2",
                font=("Segoe UI", 16, "bold" if label in ("=", "÷", "×", "+", "−") else "normal"),
                takefocus=True,
            )
            button.grid(
                row=row, column=column, sticky="nsew",
                padx=4, pady=4, ipadx=3, ipady=5
            )
            button.bind("<Enter>", lambda event, b=button, c=color: self._hover(b, c, True))
            button.bind("<Leave>", lambda event, b=button, c=color: self._hover(b, c, False))

        footer = tk.Label(
            outer,
            text="ENTER  Calculate     •     ESC  Clear     •     ⌫  Delete",
            bg=self.BG,
            fg=self.MUTED,
            font=("Segoe UI", 9),
        )
        footer.pack(fill="x", pady=(12, 0))

    def _hover(self, button, original, entering):
        if original == self.ACCENT:
            button.configure(bg=self.ACCENT_HOVER if entering else self.ACCENT)
        else:
            button.configure(bg=self.BUTTON_HOVER if entering else original)

    # ------------------------------ Input ------------------------------ #

    def insert_text(self, value):
        current = self.expression.get()
        try:
            start = self.entry.index("sel.first")
            end = self.entry.index("sel.last")
            self.entry.delete(start, end)
        except tk.TclError:
            pass

        cursor = self.entry.index(tk.INSERT)
        current = self.expression.get()
        previous = current[cursor - 1] if cursor > 0 and current else ""

        # Add multiplication for common cases such as 2(3), 2sqrt(9), or (2)(3).
        if value in ("(", "sqrt(") and previous.isdigit() or (
            value in ("(", "sqrt(") and previous == ")"
        ):
            value = "*" + value
        elif value.isdigit() and previous == ")":
            value = "*" + value

        self.entry.insert(tk.INSERT, value)
        self.entry.focus_set()

    def insert_decimal(self):
        current = self.expression.get()
        cursor = self.entry.index(tk.INSERT)
        left = current[:cursor]
        current_number = ""
        for char in reversed(left):
            if char.isdigit() or char == ".":
                current_number = char + current_number
            else:
                break
        if "." not in current_number:
            if not current_number:
                self.insert_text("0.")
            else:
                self.insert_text(".")

    def backspace(self):
        try:
            self.entry.delete("sel.first", "sel.last")
        except tk.TclError:
            cursor = self.entry.index(tk.INSERT)
            if cursor > 0:
                self.entry.delete(cursor - 1)
        self.entry.focus_set()

    def clear_entry(self):
        self.expression.set("")
        self.preview.set("Ready")
        self.entry.focus_set()

    def clear_all(self):
        self.clear_entry()

    def toggle_sign(self):
        value = self.expression.get().strip()
        if not value:
            self.insert_text("-")
        elif value.startswith("-(") and value.endswith(")"):
            self.expression.set(value[2:-1])
            self.entry.icursor(tk.END)
        else:
            self.expression.set(f"-({value})")
            self.entry.icursor(tk.END)
        self.entry.focus_set()

    # ----------------------------- Evaluation ----------------------------- #

    @staticmethod
    def format_result(value):
        if value == 0:
            return "0"
        if value.is_integer() and abs(value) < 1e15:
            return str(int(value))
        return f"{value:.12g}"

    def _schedule_preview(self, *_):
        if self._preview_after_id is not None:
            self.root.after_cancel(self._preview_after_id)
        self._preview_after_id = self.root.after(180, self._update_preview)

    def _update_preview(self):
        self._preview_after_id = None
        expression = self.expression.get().strip()
        if not expression:
            self.preview.set("Ready")
            return
        try:
            result = SafeCalculator.calculate(expression)
            self.preview.set("= " + self.format_result(result))
        except Exception:
            # Incomplete expressions are normal while the user is typing.
            self.preview.set("")

    def calculate(self):
        expression = self.expression.get().strip()
        if not expression:
            return "break"

        try:
            result = SafeCalculator.calculate(expression)
            formatted = self.format_result(result)
            self.expression.set(formatted)
            self.preview.set("= " + formatted)
            self.entry.icursor(tk.END)
            self.entry.focus_set()
        except ZeroDivisionError:
            self.preview.set("Cannot divide by zero")
        except ValueError as error:
            self.preview.set(str(error))
        except Exception:
            self.preview.set("Invalid calculation")

        return "break"

    # ----------------------------- Shortcuts ----------------------------- #

    def _bind_shortcuts(self):
        self.root.bind("<Return>", self.calculate)
        self.root.bind("<KP_Enter>", self.calculate)
        self.root.bind("<Escape>", lambda event: self.clear_all())
        self.root.bind("<Delete>", lambda event: self.clear_entry())
        self.root.bind("<Control-l>", lambda event: self.clear_all())
        self.root.bind("<Control-L>", lambda event: self.clear_all())
        self.root.bind("<KeyPress-equal>", self.calculate)
        self.root.bind("<KeyPress-x>", self._multiply_shortcut)
        self.root.bind("<KeyPress-X>", self._multiply_shortcut)

    def _multiply_shortcut(self, event):
        self.insert_text("*")
        return "break"


def main():
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
