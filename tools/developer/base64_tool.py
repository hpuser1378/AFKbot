import base64
from tkinter import ttk
from tools.base_tool import ToolFrame


class Base64Tool(ToolFrame):
    tool_name = "Base64 Encoder/Decoder"

    def build_ui(self):
        super().build_ui()
        self.input = ttk.Entry(self)
        self.input.pack(fill="x", padx=16, pady=4)
        bar = ttk.Frame(self, style="Surface.TFrame")
        bar.pack(anchor="w", padx=16)
        ttk.Button(bar, text="Encode", command=self.encode).pack(side="left", padx=3)
        ttk.Button(bar, text="Decode", command=self.decode).pack(side="left", padx=3)
        self.out = ttk.Entry(self)
        self.out.pack(fill="x", padx=16, pady=8)

    def encode(self):
        self.out.delete(0, "end")
        self.out.insert(0, base64.b64encode(self.input.get().encode()).decode())

    def decode(self):
        try:
            val = base64.b64decode(self.input.get().encode()).decode()
        except Exception:
            val = "Invalid Base64"
        self.out.delete(0, "end")
        self.out.insert(0, val)
