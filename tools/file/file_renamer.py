from pathlib import Path
from tkinter import filedialog, ttk

from tools.base_tool import ToolFrame


class FileRenamerTool(ToolFrame):
    tool_name = "File Renamer"

    def build_ui(self):
        super().build_ui()
        ttk.Button(self, text="Select Folder", command=self.pick_folder, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)
        self.out = ttk.Label(self, style="Body.TLabel", text="")
        self.out.pack(anchor="w", padx=16)

    def pick_folder(self):
        folder = filedialog.askdirectory()
        if not folder:
            return
        p = Path(folder)
        count = 0
        for i, f in enumerate(sorted([x for x in p.iterdir() if x.is_file()]), start=1):
            f.rename(f.with_name(f"file_{i}{f.suffix}"))
            count += 1
        self.out.config(text=f"Renamed {count} files")
