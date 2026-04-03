import calendar
from datetime import date
from tkinter import ttk

from tools.base_tool import ToolFrame


class CalendarTool(ToolFrame):
    tool_name = "Calendar"

    def build_ui(self):
        super().build_ui()
        today = date.today()
        cal = calendar.month(today.year, today.month)
        ttk.Label(self, text=f"{today:%B %Y}", style="Subtitle.TLabel").pack(anchor="w", padx=16)
        ttk.Label(self, text=cal, style="Body.TLabel", font=("Consolas", 10)).pack(anchor="w", padx=16, pady=8)
