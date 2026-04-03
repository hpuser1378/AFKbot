from tkinter import ttk

from tools.base_tool import ToolFrame


class LengthConverterTool(ToolFrame):
    tool_name = "Length Converter"

    def build_ui(self):
        super().build_ui()
        ttk.Label(self, text="Meters", style="Body.TLabel").pack(anchor="w", padx=16)
        self.meters = ttk.Entry(self)
        self.meters.pack(fill="x", padx=16)
        ttk.Button(self, text="Convert", command=self.convert, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Label(self, style="Body.TLabel")
        self.out.pack(anchor="w", padx=16)

    def convert(self):
        try:
            m = float(self.meters.get())
            self.out.config(text=f"Feet: {m * 3.28084:.2f} | Inches: {m * 39.3701:.2f}")
        except Exception:
            self.out.config(text="Invalid input")
