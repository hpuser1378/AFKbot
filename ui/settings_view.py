from tkinter import ttk


class SettingsView(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, style="Surface.TFrame")
        self.app = app
        self.build_ui()

    def build_ui(self):
        ttk.Label(self, text="Settings", style="Title.TLabel").pack(anchor="w", padx=16, pady=(16, 8))
        ttk.Label(self, text="Theme", style="Body.TLabel").pack(anchor="w", padx=16)
        self.theme_var = ttk.Combobox(self, values=["dark", "light"], state="readonly")
        self.theme_var.set(self.app.theme_manager.theme_name)
        self.theme_var.pack(anchor="w", padx=16, pady=6)
        ttk.Button(self, text="Apply", command=self.apply, style="Accent.TButton").pack(anchor="w", padx=16, pady=6)

    def apply(self):
        theme = self.theme_var.get()
        self.app.set_theme(theme)
