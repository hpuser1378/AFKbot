from tkinter import ttk
from tools.base_tool import ToolFrame


class TimerTool(ToolFrame):
    tool_name = "Timer"

    def build_ui(self):
        super().build_ui()
        self.remaining = 0
        ttk.Label(self, text="Seconds", style="Body.TLabel").pack(anchor="w", padx=16)
        self.entry = ttk.Entry(self)
        self.entry.insert(0, "60")
        self.entry.pack(fill="x", padx=16)
        ttk.Button(self, text="Start", command=self.start, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.label = ttk.Label(self, text="Ready", style="Body.TLabel")
        self.label.pack(anchor="w", padx=16)

    def start(self):
        try:
            self.remaining = int(self.entry.get())
            self.tick()
        except Exception:
            self.label.config(text="Invalid number")

    def tick(self):
        if self.remaining <= 0:
            self.label.config(text="Time's up!")
            return
        self.label.config(text=f"Remaining: {self.remaining}s")
        self.remaining -= 1
        self.after(1000, self.tick)
