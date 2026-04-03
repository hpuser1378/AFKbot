from tkinter import ttk
from tools.base_tool import ToolFrame


class TodoTool(ToolFrame):
    tool_name = "To-do List"

    def build_ui(self):
        super().build_ui()
        self.task = ttk.Entry(self)
        self.task.pack(fill="x", padx=16, pady=4)
        ttk.Button(self, text="Add", command=self.add, style="Accent.TButton").pack(anchor="w", padx=16)
        self.listbox = __import__('tkinter').Listbox(self)
        self.listbox.pack(fill="both", expand=True, padx=16, pady=8)

    def add(self):
        txt = self.task.get().strip()
        if txt:
            self.listbox.insert("end", txt)
            self.task.delete(0, "end")
