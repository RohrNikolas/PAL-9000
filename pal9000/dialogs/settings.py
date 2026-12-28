"""Application settings window."""

# Function overview
# +--------------------------------------+----------------------------------------------------------------------+
# | Function                             | Purpose                                                              |
# +--------------------------------------+----------------------------------------------------------------------+
# | SettingsWindow.__init__(...)         | Initialize this component and its state.                             |
# +--------------------------------------+----------------------------------------------------------------------+
# | SettingsWindow.refresh_language(...) | Refresh language.                                                    |
# +--------------------------------------+----------------------------------------------------------------------+






import webbrowser

import customtkinter as ctk
from PIL import Image

from Translations import TRANSLATIONS
from pal9000.support.windows import ThemedToplevel
from pal9000.support.core import (
    APP_NAME,
    APPEARANCE_MODES,
    ASSETS_DIR,
    BLUE,
    DEVELOPER_NAME,
    BORDER,
    FONT_BODY,
    FONT_DISPLAY,
    FONT_SIZES,
    GITHUB_URL,
    LANGUAGES,
    RELEASE_DATE,
    SCALING_OPTIONS,
    VERSION,
    TEXT,
)


class SettingsWindow(ThemedToplevel):
    # Purpose: Initialize this component and its state.
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.title("Settings")
        self.geometry("480x610")
        self.transient(parent)

        self.grid_columnconfigure(0, weight=3, minsize=230)
        self.grid_columnconfigure(1, weight=2, minsize=170)
        logo = ctk.CTkImage(
            light_image=Image.open(ASSETS_DIR / "Logo White.jpg"),
            dark_image=Image.open(ASSETS_DIR / "Logo Dark.jpg"),
            size=(180, 180),
        )
        ctk.CTkLabel(self, image=logo, text="").grid(
            row=0, column=0, rowspan=3, padx=10, pady=30
        )
        self.logo = logo
        ctk.CTkLabel(self, text=APP_NAME, font=(FONT_DISPLAY, FONT_SIZES["section_title"], "bold"), text_color=TEXT).grid(
            row=0, column=1, pady=(30, 10), padx=(10, 30)
        )
        ctk.CTkLabel(self, text=VERSION, font=(FONT_BODY, FONT_SIZES["supporting"]), text_color=TEXT).grid(
            row=1, column=1, padx=(10, 30), pady=(0, 10)
        )
        self.developer_label = ctk.CTkLabel(
            self, font=(FONT_BODY, FONT_SIZES["supporting"]), wraplength=210, justify="center", text_color=TEXT
        )
        self.developer_label.grid(row=2, column=1, padx=(10, 30), pady=10)

        ctk.CTkFrame(self, height=1, fg_color=BORDER).grid(
            row=4, column=0, columnspan=2, pady=20, padx=20, sticky="ew"
        )

        self.language_label = ctk.CTkLabel(
            self, font=(FONT_BODY, FONT_SIZES["body"]), wraplength=210, anchor="w", justify="left", text_color=TEXT
        )
        self.language_label.grid(row=5, column=0, padx=(15, 10), pady=(10, 0))
        self.language_select = ctk.CTkOptionMenu(
            self, values=list(LANGUAGES), command=parent.change_language, width=142
        )
        self.language_select.set(parent.settings["language"])
        self.language_select.grid(row=5, column=1, padx=(10, 15), pady=(10, 0), sticky="ew")

        self.appearance_label = ctk.CTkLabel(
            self, font=(FONT_BODY, FONT_SIZES["body"]), wraplength=210, anchor="w", justify="left", text_color=TEXT
        )
        self.appearance_label.grid(row=6, column=0, padx=(15, 10), pady=(10, 0))
        self.appearance_select = ctk.CTkOptionMenu(
            self, values=list(APPEARANCE_MODES), command=parent.change_appearance, width=142
        )
        self.appearance_select.set(parent.settings["appearance"])
        self.appearance_select.grid(row=6, column=1, padx=(10, 15), pady=(10, 0), sticky="ew")

        self.scaling_label = ctk.CTkLabel(
            self, font=(FONT_BODY, FONT_SIZES["body"]), wraplength=210, anchor="w", justify="left", text_color=TEXT
        )
        self.scaling_label.grid(row=7, column=0, padx=(15, 10), pady=(10, 0))
        self.scaling_select = ctk.CTkOptionMenu(
            self, values=list(SCALING_OPTIONS), command=parent.change_scaling, width=142
        )
        self.scaling_select.set(parent.settings["scale"])
        self.scaling_select.grid(row=7, column=1, padx=(10, 15), pady=(10, 0), sticky="ew")

        self.help_label = ctk.CTkLabel(
            self, font=(FONT_BODY, FONT_SIZES["body"]), wraplength=430, justify="center", text_color=TEXT
        )
        self.help_label.grid(row=8, column=0, columnspan=2, pady=(35, 0), padx=15)
        self.website_button = ctk.CTkButton(
            self,
            text=GITHUB_URL,
            font=(FONT_BODY, FONT_SIZES["body"], "underline"),
            text_color=BLUE,
            command=lambda: webbrowser.open(GITHUB_URL),
        )
        self.website_button.grid(row=9, column=0, columnspan=2, pady=(5, 0), padx=15)

        ctk.CTkFrame(self, height=1, fg_color=BORDER).grid(
            row=10, column=0, columnspan=2, pady=20, padx=20, sticky="ew"
        )
        self.reset_button = ctk.CTkButton(self, command=parent.reset_settings)
        self.reset_button.grid(row=11, column=0, padx=(20, 10), pady=(0, 20), sticky="w")
        self.accept_button = ctk.CTkButton(self, command=self.destroy)
        self.accept_button.grid(row=11, column=1, pady=(0, 20), padx=(10, 20), sticky="e")

        self.refresh_language(TRANSLATIONS[parent.settings["language"]])
        self.fit_content()
        self.center_on_screen()

    def fit_content(self) -> None:
        """Keep all existing controls visible when text or widget scaling grows."""
        self.update_idletasks()
        window_scale = self._get_window_scaling()
        width = max(480, round(self.winfo_reqwidth() / window_scale + 0.5))
        height = max(610, round(self.winfo_reqheight() / window_scale + 0.5))
        self.maxsize(max(width, self._max_width), max(height, self._max_height))
        self.minsize(width, height)
        self.maxsize(width, height)
        self.geometry(f"{width}x{height}")

    # Purpose: Refresh language.
    def refresh_language(self, translation: dict[str, str]) -> None:
        self.developer_label.configure(
            text=f"{translation['Dev']}\n{DEVELOPER_NAME}\n{RELEASE_DATE}"
        )
        self.language_label.configure(text=translation["Lang"])
        self.appearance_label.configure(text=translation["Theme"])
        self.scaling_label.configure(text=translation["Scal"])
        self.help_label.configure(text=translation["Help"])
        self.reset_button.configure(text="Reset to Default")
        self.accept_button.configure(text="Okay")
