from tkinter import ttk
from tools.base_tool import ToolFrame


class NumberSystemConverterTool(ToolFrame):
    tool_name = "Number System Converter"

    def build_ui(self):
        super().build_ui()
        ttk.Label(self, text="Decimal", style="Body.TLabel").pack(anchor="w", padx=16)
        self.dec = ttk.Entry(self)
        self.dec.pack(fill="x", padx=16)
        ttk.Button(self, text="Convert", command=self.convert, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Label(self, style="Body.TLabel")
        self.out.pack(anchor="w", padx=16)

    def convert(self):
        try:
            n = int(self.dec.get())
            self.out.config(text=f"Binary: {bin(n)} | Hex: {hex(n)}")
        except Exception:
            self.out.config(text="Invalid integer")
