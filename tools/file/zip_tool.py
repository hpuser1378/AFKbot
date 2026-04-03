import shutil
from pathlib import Path
from tkinter import filedialog, ttk

from tools.base_tool import ToolFrame


class ZipTool(ToolFrame):
    tool_name = "Zip / Unzip Tool"

    def build_ui(self):
        super().build_ui()
        bar = ttk.Frame(self, style="Surface.TFrame")
        bar.pack(anchor="w", padx=16, pady=6)
        ttk.Button(bar, text="Zip Folder", command=self.zip_folder, style="Accent.TButton").pack(side="left", padx=3)
        ttk.Button(bar, text="Unzip File", command=self.unzip_file).pack(side="left", padx=3)
        self.out = ttk.Label(self, style="Body.TLabel")
        self.out.pack(anchor="w", padx=16)

    def zip_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            dest = str(Path(folder))
            archive = shutil.make_archive(dest, "zip", folder)
            self.out.config(text=f"Created: {archive}")

    def unzip_file(self):
        zf = filedialog.askopenfilename(filetypes=[("Zip", "*.zip")])
        if zf:
            target = filedialog.askdirectory()
            if target:
                shutil.unpack_archive(zf, target)
                self.out.config(text="Archive extracted")
