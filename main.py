"""SmartTools Pro entry point."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from database.db_manager import DatabaseManager
from settings.app_config import APP_NAME, WINDOW_SIZE
from tools.registry import TOOLS
from ui.dashboard import DashboardView
from ui.login import LoginScreen
from ui.settings_view import SettingsView
from ui.theme import ThemeManager


class SmartToolsApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(APP_NAME)
        self.geometry(WINDOW_SIZE)
        self.minsize(1080, 680)

        self.db = DatabaseManager()
        theme_name = self.db.get_setting("theme", "dark") or "dark"
        self.theme_manager = ThemeManager(self, theme_name)

        self.tools = TOOLS
        self.main_shell = None
        self.content_frame = None
        self.login_screen = LoginScreen(self, self)
        self.login_screen.pack(fill="both", expand=True)

    def show_main_ui(self):
        self.login_screen.destroy()
        self.main_shell = ttk.Frame(self, style="TFrame")
        self.main_shell.pack(fill="both", expand=True)

        sidebar = ttk.Frame(self.main_shell, style="Sidebar.TFrame", width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        ttk.Label(sidebar, text=APP_NAME, style="Subtitle.TLabel").pack(anchor="w", padx=14, pady=(16, 10))
        ttk.Button(sidebar, text="Dashboard", command=self.show_dashboard).pack(fill="x", padx=12, pady=4)
        ttk.Button(sidebar, text="Favorites", command=self.show_favorites).pack(fill="x", padx=12, pady=4)
        ttk.Button(sidebar, text="History", command=self.show_history).pack(fill="x", padx=12, pady=4)
        ttk.Button(sidebar, text="Settings", command=self.show_settings).pack(fill="x", padx=12, pady=4)

        self.content_frame = ttk.Frame(self.main_shell, style="TFrame")
        self.content_frame.pack(side="left", fill="both", expand=True)
        self.show_dashboard()

    def clear_content(self):
        for child in self.content_frame.winfo_children():
            child.destroy()

    def show_dashboard(self):
        self.clear_content()
        DashboardView(self.content_frame, self).pack(fill="both", expand=True)

    def show_favorites(self):
        self.clear_content()
        view = ttk.Frame(self.content_frame, style="Surface.TFrame")
        view.pack(fill="both", expand=True)
        ttk.Label(view, text="Favorite Tools", style="Title.TLabel").pack(anchor="w", padx=16, pady=10)
        favorites = self.db.get_favorites()
        for _, name, _, klass in [t for t in self.tools if t[1] in favorites]:
            ttk.Button(view, text=name, command=lambda k=klass, n=name: self.open_tool(k, n)).pack(anchor="w", padx=16, pady=4)

    def show_history(self):
        self.clear_content()
        view = ttk.Frame(self.content_frame, style="Surface.TFrame")
        view.pack(fill="both", expand=True)
        ttk.Label(view, text="Recent History", style="Title.TLabel").pack(anchor="w", padx=16, pady=10)
        for tool_name, action, created_at in self.db.recent_history(25):
            ttk.Label(view, text=f"{created_at} - {tool_name} ({action})", style="Body.TLabel").pack(anchor="w", padx=16, pady=2)

    def show_settings(self):
        self.clear_content()
        SettingsView(self.content_frame, self).pack(fill="both", expand=True)

    def set_theme(self, theme: str):
        self.theme_manager.apply_theme(theme)
        self.db.set_setting("theme", theme)
        self.show_dashboard()

    def open_tool(self, klass, name: str):
        self.db.add_history(name, "opened")
        win = tk.Toplevel(self)
        win.title(f"{APP_NAME} - {name}")
        win.geometry("900x620")
        frame = klass(win, self)
        frame.pack(fill="both", expand=True)


if __name__ == "__main__":
    SmartToolsApp().mainloop()
