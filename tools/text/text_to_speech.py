from tkinter import ttk
import tkinter as tk

from tools.base_tool import ToolFrame


class TextToSpeechTool(ToolFrame):
    tool_name = "Text to Speech"

    def build_ui(self):
        super().build_ui()
        self.text = tk.Text(self, height=10, bg="#111827", fg="#e8ebf3", insertbackground="white")
        self.text.pack(fill="both", expand=True, padx=16, pady=8)
        ttk.Button(self, text="Speak", command=self.speak, style="Accent.TButton").pack(anchor="w", padx=16)
        self.out = ttk.Label(self, style="Muted.TLabel", text="Uses pyttsx3 if installed.")
        self.out.pack(anchor="w", padx=16, pady=6)

    def speak(self):
        text = self.text.get("1.0", "end-1c").strip()
        if not text:
            self.out.config(text="Please enter text.")
            return
        try:
            import pyttsx3

            engine = pyttsx3.init()
            engine.say(text)
            engine.runAndWait()
            self.out.config(text="Playback complete")
        except Exception:
            self.out.config(text="pyttsx3 not available in this environment")
