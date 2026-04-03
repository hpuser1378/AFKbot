import hashlib
from tkinter import ttk
from tools.base_tool import ToolFrame


class HashGeneratorTool(ToolFrame):
    tool_name = "Hash Generator"

    def build_ui(self):
        super().build_ui()
        self.entry = ttk.Entry(self)
        self.entry.pack(fill="x", padx=16)
        ttk.Button(self, text="Generate SHA256", command=self.gen, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Entry(self)
        self.out.pack(fill="x", padx=16)

    def gen(self):
        digest = hashlib.sha256(self.entry.get().encode()).hexdigest()
        self.out.delete(0, "end")
        self.out.insert(0, digest)
