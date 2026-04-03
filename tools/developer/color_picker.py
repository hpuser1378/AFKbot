from tkinter import colorchooser, ttk
from tools.base_tool import ToolFrame


class ColorPickerTool(ToolFrame):
    tool_name = "Color Picker"

    def build_ui(self):
        super().build_ui()
        ttk.Button(self, text="Pick Color", command=self.pick, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Label(self, style="Body.TLabel", text="#------")
        self.out.pack(anchor="w", padx=16)

    def pick(self):
        _, hex_color = colorchooser.askcolor()
        if hex_color:
            self.out.config(text=hex_color)
