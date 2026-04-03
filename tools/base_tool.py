"""Base classes for SmartTools Pro tools."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class ToolFrame(ttk.Frame):
    tool_name = "Tool"

    def __init__(self, parent, app) -> None:
        super().__init__(parent)
        self.app = app
        self.configure(style="Surface.TFrame")
        self.build_ui()

    def build_ui(self) -> None:
        title = ttk.Label(self, text=self.tool_name, style="Title.TLabel")
        title.pack(anchor="w", padx=16, pady=(16, 8))
        ttk.Label(self, text="This tool is ready.", style="Body.TLabel").pack(anchor="w", padx=16)


class PlaceholderTool(ToolFrame):
    description = ""

    def build_ui(self) -> None:
        title = ttk.Label(self, text=self.tool_name, style="Title.TLabel")
        title.pack(anchor="w", padx=16, pady=(16, 8))
        ttk.Label(self, text=self.description, style="Body.TLabel", wraplength=760).pack(
            anchor="w", padx=16, pady=(0, 8)
        )
        ttk.Label(
            self,
            text="Professional module scaffolded and ready for extension.",
            style="Muted.TLabel",
        ).pack(anchor="w", padx=16)
