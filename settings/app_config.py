"""Application level constants and defaults for SmartTools Pro."""

APP_NAME = "SmartTools Pro"
APP_VERSION = "1.0.0"
WINDOW_SIZE = "1280x780"

THEMES = {
    "dark": {
        "bg": "#151821",
        "surface": "#1e2230",
        "surface_alt": "#272d3d",
        "text": "#e8ebf3",
        "muted": "#9aa3b5",
        "accent": "#5da7ff",
        "danger": "#ef6b73",
        "success": "#42c28f",
    },
    "light": {
        "bg": "#f2f5fb",
        "surface": "#ffffff",
        "surface_alt": "#e6ebf5",
        "text": "#101523",
        "muted": "#5b6478",
        "accent": "#2f72f3",
        "danger": "#dd4f58",
        "success": "#2e9a6b",
    },
}

DEFAULT_SETTINGS = {
    "theme": "dark",
    "favorites": "[]",
    "window_geometry": WINDOW_SIZE,
}
