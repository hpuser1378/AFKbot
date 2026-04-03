import random
import string
from tkinter import ttk

from tools.base_tool import ToolFrame


class PasswordGeneratorTool(ToolFrame):
    tool_name = "Password Generator"

    def build_ui(self):
        super().build_ui()
        ttk.Label(self, text="Length", style="Body.TLabel").pack(anchor="w", padx=16)
        self.length = ttk.Entry(self)
        self.length.insert(0, "16")
        self.length.pack(fill="x", padx=16)
        ttk.Button(self, text="Generate", command=self.generate, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Entry(self)
        self.out.pack(fill="x", padx=16)

    def generate(self):
        try:
            n = max(4, int(self.length.get()))
        except Exception:
            n = 12
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        pwd = "".join(random.choice(chars) for _ in range(n))
        self.out.delete(0, "end")
        self.out.insert(0, pwd)
