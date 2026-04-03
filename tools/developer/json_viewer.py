import json
from tkinter import ttk, filedialog
import tkinter as tk
from tools.base_tool import ToolFrame


class JSONViewerTool(ToolFrame):
    tool_name = "JSON Viewer"

    def build_ui(self):
        super().build_ui()
        ttk.Button(self, text="Open JSON", command=self.open_json, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.text = tk.Text(self, height=20, bg="#111827", fg="#e8ebf3")
        self.text.pack(fill="both", expand=True, padx=16, pady=8)

    def open_json(self):
        path = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if path:
            with open(path, "r", encoding="utf-8") as f:
                obj = json.load(f)
            self.text.delete("1.0", "end")
            self.text.insert("1.0", json.dumps(obj, indent=2))
