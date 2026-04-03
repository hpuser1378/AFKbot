from tkinter import filedialog, ttk
import tkinter as tk

from tools.base_tool import ToolFrame


class NotepadTool(ToolFrame):
    tool_name = "Notepad"

    def build_ui(self):
        super().build_ui()
        bar = ttk.Frame(self, style="Surface.TFrame")
        bar.pack(fill="x", padx=16, pady=4)
        ttk.Button(bar, text="Open", command=self.open_file).pack(side="left", padx=4)
        ttk.Button(bar, text="Save", command=self.save_file).pack(side="left", padx=4)
        self.text = tk.Text(self, height=20, bg="#111827", fg="#e8ebf3", insertbackground="white")
        self.text.pack(fill="both", expand=True, padx=16, pady=8)

    def open_file(self):
        path = filedialog.askopenfilename(filetypes=[("Text", "*.txt"), ("All", "*.*")])
        if path:
            with open(path, "r", encoding="utf-8") as f:
                self.text.delete("1.0", "end")
                self.text.insert("1.0", f.read())

    def save_file(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(self.text.get("1.0", "end-1c"))
