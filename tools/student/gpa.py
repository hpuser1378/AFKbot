from tkinter import ttk
from tools.base_tool import ToolFrame


class GPATool(ToolFrame):
    tool_name = "GPA Calculator"

    def build_ui(self):
        super().build_ui()
        ttk.Label(self, text="Grades (comma-separated, 0-4)", style="Body.TLabel").pack(anchor="w", padx=16)
        self.entry = ttk.Entry(self)
        self.entry.pack(fill="x", padx=16)
        ttk.Button(self, text="Calculate", command=self.calc, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Label(self, style="Body.TLabel")
        self.out.pack(anchor="w", padx=16)

    def calc(self):
        try:
            values = [float(v.strip()) for v in self.entry.get().split(",") if v.strip()]
            gpa = sum(values) / len(values)
            self.out.config(text=f"GPA: {gpa:.2f}")
        except Exception:
            self.out.config(text="Invalid format")
