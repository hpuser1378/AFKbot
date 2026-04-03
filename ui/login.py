from tkinter import ttk


class LoginScreen(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, style="TFrame")
        self.app = app
        self.build_ui()

    def build_ui(self):
        card = ttk.Frame(self, style="Surface.TFrame")
        card.place(relx=0.5, rely=0.5, anchor="center", width=400, height=280)
        ttk.Label(card, text="SmartTools Pro", style="Title.TLabel").pack(pady=(22, 4))
        ttk.Label(card, text="Secure Login", style="Muted.TLabel").pack()
        self.user = ttk.Entry(card)
        self.user.insert(0, "admin")
        self.user.pack(fill="x", padx=28, pady=(24, 8))
        self.pwd = ttk.Entry(card, show="*")
        self.pwd.insert(0, "admin123")
        self.pwd.pack(fill="x", padx=28, pady=8)
        ttk.Button(card, text="Login", style="Accent.TButton", command=self.login).pack(pady=16)
        self.msg = ttk.Label(card, text="Default: admin / admin123", style="Muted.TLabel")
        self.msg.pack()

    def login(self):
        if self.app.db.verify_user(self.user.get(), self.pwd.get()):
            self.app.show_main_ui()
        else:
            self.msg.config(text="Invalid credentials")
