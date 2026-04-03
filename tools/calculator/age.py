from datetime import date, datetime
from tkinter import ttk

from tools.base_tool import ToolFrame


class AgeCalculatorTool(ToolFrame):
    tool_name = "Age Calculator"

    def build_ui(self):
        super().build_ui()
        ttk.Label(self, text="DOB (YYYY-MM-DD)", style="Body.TLabel").pack(anchor="w", padx=16)
        self.dob = ttk.Entry(self)
        self.dob.pack(fill="x", padx=16, pady=4)
        ttk.Button(self, text="Calculate", command=self.calc, style="Accent.TButton").pack(anchor="w", padx=16)
        self.out = ttk.Label(self, style="Body.TLabel")
        self.out.pack(anchor="w", padx=16, pady=8)

    def calc(self):
        try:
            b = datetime.strptime(self.dob.get(), "%Y-%m-%d").date()
            today = date.today()
            years = today.year - b.year - ((today.month, today.day) < (b.month, b.day))
            self.out.config(text=f"Age: {years} years")
        except Exception:
            self.out.config(text="Invalid date")
