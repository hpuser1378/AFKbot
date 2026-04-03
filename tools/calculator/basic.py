import tkinter as tk
from tkinter import ttk

from tools.base_tool import ToolFrame


class BasicCalculatorTool(ToolFrame):
    tool_name = "Basic Calculator"

    def build_ui(self):
        super().build_ui()
        self.expr = tk.StringVar(value="")
        entry = ttk.Entry(self, textvariable=self.expr, font=("Consolas", 14))
        entry.pack(fill="x", padx=16, pady=8)
        grid = ttk.Frame(self, style="Surface.TFrame")
        grid.pack(padx=16, pady=8)
        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "0", ".", "=", "+",
            "C",
        ]
        for i, txt in enumerate(buttons):
            cmd = (lambda t=txt: self.on_click(t))
            ttk.Button(grid, text=txt, command=cmd, width=6).grid(row=i // 4, column=i % 4, padx=4, pady=4)

    def on_click(self, token):
        if token == "C":
            self.expr.set("")
            return
        if token == "=":
            try:
                self.expr.set(str(eval(self.expr.get(), {"__builtins__": {}}, {})))
            except Exception:
                self.expr.set("Error")
            return
        self.expr.set(self.expr.get() + token)
