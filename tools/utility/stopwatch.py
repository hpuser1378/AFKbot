import time
from tkinter import ttk

from tools.base_tool import ToolFrame


class StopwatchTool(ToolFrame):
    tool_name = "Stopwatch"

    def build_ui(self):
        super().build_ui()
        self.running = False
        self.start_time = 0.0
        self.elapsed = 0.0
        self.label = ttk.Label(self, text="00:00:00", style="Title.TLabel")
        self.label.pack(anchor="w", padx=16, pady=8)
        bar = ttk.Frame(self, style="Surface.TFrame")
        bar.pack(anchor="w", padx=16)
        ttk.Button(bar, text="Start", command=self.start).pack(side="left", padx=3)
        ttk.Button(bar, text="Stop", command=self.stop).pack(side="left", padx=3)
        ttk.Button(bar, text="Reset", command=self.reset).pack(side="left", padx=3)

    def start(self):
        if not self.running:
            self.running = True
            self.start_time = time.time() - self.elapsed
            self.tick()

    def stop(self):
        self.running = False

    def reset(self):
        self.running = False
        self.elapsed = 0.0
        self.label.config(text="00:00:00")

    def tick(self):
        if self.running:
            self.elapsed = time.time() - self.start_time
            h = int(self.elapsed // 3600)
            m = int((self.elapsed % 3600) // 60)
            s = int(self.elapsed % 60)
            self.label.config(text=f"{h:02}:{m:02}:{s:02}")
            self.after(250, self.tick)
