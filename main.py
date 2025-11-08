import tkinter as tk
from tkinter import ttk, messagebox
import math

class ProCalc(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pro Calc - Professional Scientific Calculator")
        self.geometry("420x620")
        self.configure(bg="#121212")
        self.resizable(False, False)
        self.expression = ""
        self.create_ui()

    def create_ui(self):
        display_frame = tk.Frame(self, bg="#1e1e1e")
        display_frame.pack(expand=True, fill="both", padx=10, pady=10)

        self.entry_text = tk.StringVar()
        self.entry = ttk.Entry(display_frame, textvariable=self.entry_text, font=("Consolas", 24), justify="right")
        self.entry.pack(expand=True, fill="both", ipady=20, padx=5, pady=5)

        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TButton",
                        font=("Consolas", 14, "bold"),
                        padding=10,
                        background="#333",
                        foreground="#fff")

        buttons_frame = tk.Frame(self, bg="#121212")
        buttons_frame.pack(expand=True, fill="both", padx=10, pady=5)

        buttons = [
            ["C", "(", ")", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "π", "="],
            ["sin", "cos", "tan", "√"],
            ["log", "ln", "^", "x!"]
        ]

        for r, row in enumerate(buttons):
            for c, btn_text in enumerate(row):
                btn = ttk.Button(buttons_frame, text=btn_text, command=lambda val=btn_text: self.click(val))
                btn.grid(row=r, column=c, sticky="nsew", padx=5, pady=5)

        for i in range(7):
            buttons_frame.rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.columnconfigure(i, weight=1)

    def click(self, value):
        if value == "C":
            self.expression = ""
            self.entry_text.set("")
        elif value == "=":
            self.calculate()
        elif value == "π":
            self.expression += str(math.pi)
            self.entry_text.set(self.expression)
        elif value == "√":
            self.expression += "math.sqrt("
            self.entry_text.set(self.expression)
        elif value == "x!":
            self.expression += "math.factorial("
            self.entry_text.set(self.expression)
        elif value in ["sin", "cos", "tan", "log", "ln"]:
            if value == "ln":
                self.expression += "math.log("
            elif value == "log":
                self.expression += "math.log10("
            else:
                self.expression += f"math.{value}("
            self.entry_text.set(self.expression)
        elif value in ["×", "÷"]:
            self.expression += "*" if value == "×" else "/"
            self.entry_text.set(self.expression)
        elif value == "^":
            self.expression += "**"
            self.entry_text.set(self.expression)
        else:
            self.expression += value
            self.entry_text.set(self.expression)

    def calculate(self):
        try:
            expr = self.expression
            if expr.endswith("("):
                expr += "0)"  # Fix for empty brackets
            result = eval(expr)
            self.entry_text.set(result)
            self.expression = str(result)
        except Exception as e:
            messagebox.showerror("Error", "Invalid Expression")
            self.entry_text.set("")
            self.expression = ""


if __name__ == "__main__":
    app = ProCalc()
    app.mainloop()