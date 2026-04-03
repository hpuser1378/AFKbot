"""Theme manager and ttk style registration."""

from tkinter import ttk

from settings.app_config import THEMES


class ThemeManager:
    def __init__(self, root, theme_name: str = "dark") -> None:
        self.root = root
        self.style = ttk.Style(root)
        self.theme_name = theme_name if theme_name in THEMES else "dark"
        self.apply_theme(self.theme_name)

    @property
    def colors(self):
        return THEMES[self.theme_name]

    def apply_theme(self, theme_name: str) -> None:
        self.theme_name = theme_name
        c = THEMES[theme_name]
        self.root.configure(bg=c["bg"])
        self.style.theme_use("clam")
        self.style.configure("TFrame", background=c["bg"])
        self.style.configure("Surface.TFrame", background=c["surface"])
        self.style.configure("Sidebar.TFrame", background=c["surface_alt"])
        self.style.configure("Card.TFrame", background=c["surface_alt"], relief="flat")
        self.style.configure("TLabel", background=c["bg"], foreground=c["text"])
        self.style.configure("Title.TLabel", font=("Segoe UI", 16, "bold"), foreground=c["text"], background=c["surface"])
        self.style.configure("Subtitle.TLabel", font=("Segoe UI", 12, "bold"), foreground=c["text"], background=c["surface_alt"])
        self.style.configure("Body.TLabel", font=("Segoe UI", 10), foreground=c["text"], background=c["surface"])
        self.style.configure("Muted.TLabel", font=("Segoe UI", 9), foreground=c["muted"], background=c["surface"])
        self.style.configure("TButton", font=("Segoe UI", 10), padding=6)
        self.style.configure("Accent.TButton", foreground="white", background=c["accent"])
        self.style.map("Accent.TButton", background=[("active", c["accent"])])
        self.style.configure("TEntry", fieldbackground=c["surface_alt"], foreground=c["text"])
        self.style.configure("TNotebook", background=c["bg"], borderwidth=0)
        self.style.configure("TNotebook.Tab", padding=(10, 6))
