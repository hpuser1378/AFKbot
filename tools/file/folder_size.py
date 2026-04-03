from pathlib import Path
from tkinter import filedialog, ttk

from tools.base_tool import ToolFrame


class FolderSizeTool(ToolFrame):
    tool_name = "Folder Size Checker"

    def build_ui(self):
        super().build_ui()
        ttk.Button(self, text="Select Folder", command=self.pick, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Label(self, style="Body.TLabel")
        self.out.pack(anchor="w", padx=16)

    def pick(self):
        folder = filedialog.askdirectory()
        if not folder:
            return
        size = sum(f.stat().st_size for f in Path(folder).rglob("*") if f.is_file())
        self.out.config(text=f"Size: {size / (1024 * 1024):.2f} MB")
