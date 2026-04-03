from tkinter import ttk
from tools.base_tool import ToolFrame


class TemperatureConverterTool(ToolFrame):
    tool_name = "Temperature Converter"

    def build_ui(self):
        super().build_ui()
        ttk.Label(self, text="Celsius", style="Body.TLabel").pack(anchor="w", padx=16)
        self.c = ttk.Entry(self)
        self.c.pack(fill="x", padx=16)
        ttk.Button(self, text="Convert", command=self.convert, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Label(self, style="Body.TLabel")
        self.out.pack(anchor="w", padx=16)

    def convert(self):
        try:
            c = float(self.c.get())
            self.out.config(text=f"Fahrenheit: {(c * 9/5) + 32:.2f}")
        except Exception:
            self.out.config(text="Invalid input")
