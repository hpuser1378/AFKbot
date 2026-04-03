from tkinter import ttk
from tools.base_tool import ToolFrame


class WeightConverterTool(ToolFrame):
    tool_name = "Weight Converter"

    def build_ui(self):
        super().build_ui()
        ttk.Label(self, text="Kilograms", style="Body.TLabel").pack(anchor="w", padx=16)
        self.kg = ttk.Entry(self)
        self.kg.pack(fill="x", padx=16)
        ttk.Button(self, text="Convert", command=self.convert, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Label(self, style="Body.TLabel")
        self.out.pack(anchor="w", padx=16)

    def convert(self):
        try:
            kg = float(self.kg.get())
            self.out.config(text=f"Pounds: {kg * 2.20462:.2f}")
        except Exception:
            self.out.config(text="Invalid input")
