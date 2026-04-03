from tkinter import ttk

from tools.base_tool import ToolFrame


class BMITool(ToolFrame):
    tool_name = "BMI Calculator"

    def build_ui(self):
        super().build_ui()
        ttk.Label(self, text="Weight (kg)", style="Body.TLabel").pack(anchor="w", padx=16)
        self.weight = ttk.Entry(self)
        self.weight.pack(fill="x", padx=16, pady=2)
        ttk.Label(self, text="Height (m)", style="Body.TLabel").pack(anchor="w", padx=16)
        self.height = ttk.Entry(self)
        self.height.pack(fill="x", padx=16, pady=2)
        ttk.Button(self, text="Calculate", command=self.calc, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Label(self, style="Body.TLabel")
        self.out.pack(anchor="w", padx=16)

    def calc(self):
        try:
            w, h = float(self.weight.get()), float(self.height.get())
            bmi = w / (h * h)
            self.out.config(text=f"BMI: {bmi:.2f}")
        except Exception:
            self.out.config(text="Invalid input")
