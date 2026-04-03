from tkinter import ttk

from tools.base_tool import ToolFrame


class PercentageCalculatorTool(ToolFrame):
    tool_name = "Percentage Calculator"

    def build_ui(self):
        super().build_ui()
        self.part = ttk.Entry(self)
        self.whole = ttk.Entry(self)
        ttk.Label(self, text="Part", style="Body.TLabel").pack(anchor="w", padx=16)
        self.part.pack(fill="x", padx=16, pady=2)
        ttk.Label(self, text="Whole", style="Body.TLabel").pack(anchor="w", padx=16)
        self.whole.pack(fill="x", padx=16, pady=2)
        ttk.Button(self, text="Calculate", command=self.calc, style="Accent.TButton").pack(padx=16, pady=6, anchor="w")
        self.result = ttk.Label(self, style="Body.TLabel")
        self.result.pack(anchor="w", padx=16)

    def calc(self):
        try:
            p = float(self.part.get())
            w = float(self.whole.get())
            self.result.config(text=f"{(p / w) * 100:.2f}%")
        except Exception:
            self.result.config(text="Invalid input")
