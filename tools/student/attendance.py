from tkinter import ttk
from tools.base_tool import ToolFrame


class AttendanceTool(ToolFrame):
    tool_name = "Attendance Calculator"

    def build_ui(self):
        super().build_ui()
        ttk.Label(self, text="Classes Attended", style="Body.TLabel").pack(anchor="w", padx=16)
        self.a = ttk.Entry(self)
        self.a.pack(fill="x", padx=16)
        ttk.Label(self, text="Total Classes", style="Body.TLabel").pack(anchor="w", padx=16)
        self.t = ttk.Entry(self)
        self.t.pack(fill="x", padx=16)
        ttk.Button(self, text="Calculate", command=self.calc, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Label(self, style="Body.TLabel")
        self.out.pack(anchor="w", padx=16)

    def calc(self):
        try:
            a, t = int(self.a.get()), int(self.t.get())
            self.out.config(text=f"Attendance: {(a/t)*100:.2f}%")
        except Exception:
            self.out.config(text="Invalid input")
