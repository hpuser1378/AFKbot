from tkinter import ttk
import tkinter as tk
from tools.base_tool import ToolFrame


class WordCounterTool(ToolFrame):
    tool_name = "Word Counter"

    def build_ui(self):
        super().build_ui()
        self.text = tk.Text(self, height=15, bg="#111827", fg="#e8ebf3", insertbackground="white")
        self.text.pack(fill="both", expand=True, padx=16, pady=8)
        ttk.Button(self, text="Count", command=self.count, style="Accent.TButton").pack(anchor="w", padx=16)
        self.out = ttk.Label(self, style="Body.TLabel")
        self.out.pack(anchor="w", padx=16, pady=6)

    def count(self):
        content = self.text.get("1.0", "end-1c")
        words = len([w for w in content.split() if w])
        chars = len(content)
        self.out.config(text=f"Words: {words} | Characters: {chars}")
