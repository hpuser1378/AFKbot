from tkinter import ttk


class DashboardView(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, style="Surface.TFrame")
        self.app = app
        self.cards_container = None
        self.search_var = __import__('tkinter').StringVar()
        self.build_ui()

    def build_ui(self):
        top = ttk.Frame(self, style="Surface.TFrame")
        top.pack(fill="x", padx=16, pady=12)
        ttk.Label(top, text="Dashboard", style="Title.TLabel").pack(side="left")
        search = ttk.Entry(top, textvariable=self.search_var)
        search.pack(side="right", fill="x", expand=True, padx=(12, 0))
        search.bind("<KeyRelease>", lambda _e: self.render_cards())

        self.cards_container = ttk.Frame(self, style="Surface.TFrame")
        self.cards_container.pack(fill="both", expand=True, padx=16, pady=8)
        self.render_cards()

    def render_cards(self):
        for child in self.cards_container.winfo_children():
            child.destroy()

        query = self.search_var.get().strip().lower()
        filtered = [t for t in self.app.tools if query in t[1].lower()]
        favorites = self.app.db.get_favorites()

        for idx, (icon, name, category, klass) in enumerate(filtered):
            card = ttk.Frame(self.cards_container, style="Card.TFrame")
            row, col = divmod(idx, 4)
            card.grid(row=row, column=col, sticky="nsew", padx=8, pady=8)
            self.cards_container.grid_columnconfigure(col, weight=1)

            ttk.Label(card, text=icon, style="Subtitle.TLabel").pack(anchor="w", padx=10, pady=(10, 2))
            ttk.Label(card, text=name, style="Subtitle.TLabel").pack(anchor="w", padx=10)
            ttk.Label(card, text=category, style="Muted.TLabel").pack(anchor="w", padx=10, pady=(2, 8))
            btns = ttk.Frame(card, style="Card.TFrame")
            btns.pack(fill="x", padx=10, pady=(0, 10))
            ttk.Button(btns, text="Open", command=lambda k=klass, n=name: self.app.open_tool(k, n)).pack(side="left")
            fav = "★" if name in favorites else "☆"
            ttk.Button(btns, text=fav, width=3, command=lambda n=name: self.toggle_fav(n)).pack(side="right")

    def toggle_fav(self, name: str):
        self.app.db.toggle_favorite(name)
        self.render_cards()
