"""Tkinter-based math calculator with basic arithmetic operations."""

import tkinter as tk
from tkinter import messagebox, ttk


class MathAgent:
    """Perform arithmetic operations for the calculator GUI."""

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a - b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b

    @staticmethod
    def modulus(a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot use modulus with zero.")
        return a % b


class CalculatorGUI:
    """Build and manage the calculator window and its actions."""

    def __init__(self, root):
        self.root = root
        self.root.title("Math Calculator Agent")
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg="#eaf4ff")

        self.agent = MathAgent()
        self._setup_styles()
        self._build_widgets()

    def _setup_styles(self):
        style = ttk.Style(self.root)
        if "clam" in style.theme_names():
            style.theme_use("clam")

        style.configure("TLabel", font=("Segoe UI", 10), foreground="#16324f")
        style.configure("Title.TLabel", font=("Segoe UI", 18, "bold"), foreground="#0f4c81")
        style.configure("Result.TLabel", font=("Segoe UI", 11, "bold"), foreground="#0b4f8a")
        style.configure("TEntry", padding=6)
        style.configure("Action.TButton", font=("Segoe UI", 10, "bold"))
        style.map(
            "Action.TButton",
            background=[("active", "#5b8def"), ("!disabled", "#4a7ae8")],
            foreground=[("active", "white"), ("!disabled", "white")],
        )
        style.configure("Secondary.TButton", font=("Segoe UI", 10))

    def _build_widgets(self):
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.grid(row=0, column=0, sticky="nsew")
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        ttk.Label(main_frame, text="Math Calculator Agent", style="Title.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 12)
        )
        ttk.Label(main_frame, text="Enter two numbers:", style="TLabel").grid(
            row=1, column=0, columnspan=2, sticky="w", pady=(0, 8)
        )

        ttk.Label(main_frame, text="First Number").grid(row=2, column=0, sticky="w", pady=4)
        self.first_entry = ttk.Entry(main_frame, width=25)
        self.first_entry.grid(row=2, column=1, sticky="ew", pady=4)

        ttk.Label(main_frame, text="Second Number").grid(row=3, column=0, sticky="w", pady=4)
        self.second_entry = ttk.Entry(main_frame, width=25)
        self.second_entry.grid(row=3, column=1, sticky="ew", pady=4)

        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(12, 10))

        buttons = [
            ("+", self._on_add),
            ("-", self._on_subtract),
            ("*", self._on_multiply),
            ("/", self._on_divide),
            ("%", self._on_modulus),
        ]

        for index, (label, command) in enumerate(buttons):
            ttk.Button(button_frame, text=label, command=command, style="Action.TButton").grid(
                row=0, column=index, padx=3, sticky="ew"
            )

        ttk.Button(main_frame, text="Clear", command=self._on_clear, style="Secondary.TButton").grid(
            row=5, column=0, pady=(6, 4), padx=(0, 6), sticky="ew"
        )
        ttk.Button(main_frame, text="Exit", command=self.root.destroy, style="Secondary.TButton").grid(
            row=5, column=1, pady=(6, 4), sticky="ew"
        )

        self.result_var = tk.StringVar(value="Result: ")
        ttk.Label(main_frame, textvariable=self.result_var, style="Result.TLabel").grid(
            row=6, column=0, columnspan=2, sticky="w", pady=(8, 0)
        )

        main_frame.columnconfigure(1, weight=1)
        self.first_entry.focus_set()
        self.root.bind("<Return>", lambda event: self._perform_operation("add"))

    def _get_numbers(self):
        first_value = self.first_entry.get().strip()
        second_value = self.second_entry.get().strip()

        if not first_value or not second_value:
            raise ValueError("Please enter values in both fields.")

        try:
            first_number = float(first_value)
            second_number = float(second_value)
        except ValueError as exc:
            raise ValueError("Please enter valid numeric values.") from exc

        return first_number, second_number

    def _show_result(self, value):
        self.result_var.set(f"Result: {value}")

    def _handle_error(self, error):
        messagebox.showerror("Error", str(error))
        self.result_var.set("Result: Error")

    def _perform_operation(self, operation_name):
        try:
            a, b = self._get_numbers()
            if operation_name == "add":
                result = self.agent.add(a, b)
            elif operation_name == "subtract":
                result = self.agent.subtract(a, b)
            elif operation_name == "multiply":
                result = self.agent.multiply(a, b)
            elif operation_name == "divide":
                result = self.agent.divide(a, b)
            elif operation_name == "modulus":
                result = self.agent.modulus(a, b)
            else:
                raise ValueError("Unknown operation")
            self._show_result(result)
        except (ValueError, ZeroDivisionError) as error:
            self._handle_error(error)

    def _on_add(self):
        self._perform_operation("add")

    def _on_subtract(self):
        self._perform_operation("subtract")

    def _on_multiply(self):
        self._perform_operation("multiply")

    def _on_divide(self):
        self._perform_operation("divide")

    def _on_modulus(self):
        self._perform_operation("modulus")

    def _on_clear(self):
        self.first_entry.delete(0, tk.END)
        self.second_entry.delete(0, tk.END)
        self.result_var.set("Result: ")
        self.first_entry.focus_set()


def main():
    """Create the Tkinter window and run the app."""
    root = tk.Tk()
    CalculatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
