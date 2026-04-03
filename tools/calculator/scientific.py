import math
import tkinter as tk
from tkinter import ttk

from tools.base_tool import ToolFrame


class ScientificCalculatorTool(ToolFrame):
    tool_name = "Scientific Calculator"

    def build_ui(self):
        super().build_ui()
        self.expr = tk.StringVar()
        ttk.Entry(self, textvariable=self.expr, font=("Consolas", 13)).pack(fill="x", padx=16, pady=8)
        ttk.Button(self, text="Evaluate", command=self.calculate, style="Accent.TButton").pack(padx=16, pady=6, anchor="w")
        self.output = ttk.Label(self, text="", style="Body.TLabel")
        self.output.pack(padx=16, anchor="w")

    def calculate(self):
        namespace = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
        namespace["abs"] = abs
        try:
            res = eval(self.expr.get(), {"__builtins__": {}}, namespace)
            self.output.config(text=f"Result: {res}")
        except Exception as ex:
            self.output.config(text=f"Error: {ex}")
