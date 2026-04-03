from tkinter import ttk
import tkinter as tk
from tools.base_tool import ToolFrame


class CaseConverterTool(ToolFrame):
    tool_name = "Case Converter"

    def build_ui(self):
        super().build_ui()
        self.input = tk.Text(self, height=8, bg="#111827", fg="#e8ebf3", insertbackground="white")
        self.input.pack(fill="x", padx=16, pady=8)
        bar = ttk.Frame(self, style="Surface.TFrame")
        bar.pack(anchor="w", padx=16)
        ttk.Button(bar, text="UPPER", command=lambda: self.convert("upper")).pack(side="left", padx=3)
        ttk.Button(bar, text="lower", command=lambda: self.convert("lower")).pack(side="left", padx=3)
        ttk.Button(bar, text="Title", command=lambda: self.convert("title")).pack(side="left", padx=3)
        self.out = tk.Text(self, height=8, bg="#111827", fg="#e8ebf3", insertbackground="white")
        self.out.pack(fill="x", padx=16, pady=8)

    def convert(self, mode):
        txt = self.input.get("1.0", "end-1c")
        mapping = {"upper": txt.upper(), "lower": txt.lower(), "title": txt.title()}
        self.out.delete("1.0", "end")
        self.out.insert("1.0", mapping[mode])
